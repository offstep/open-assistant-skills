"""Opt-in LLM behavioral smoke tests using APInex's OpenAI-compatible API.

Requires APINEX_API_KEY. Defaults to an APInex Free-category model; no paid
fallback is attempted. The provider may still enforce account eligibility,
daily allowance, check-in, and rate limits.
"""
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = os.getenv("APINEX_MODEL", "free/deepseek-v4.1-flash")
BASE_URL = os.getenv("APINEX_BASE_URL", "https://api.apinex.bond/v1").rstrip("/")
API_URL = BASE_URL + "/chat/completions"
MIN_REQUEST_INTERVAL = float(os.getenv("APINEX_MIN_REQUEST_INTERVAL_SECONDS", "15"))
REQUEST_TIMEOUT = float(os.getenv("APINEX_REQUEST_TIMEOUT_SECONDS", "180"))
MAX_REQUEST_ATTEMPTS = int(os.getenv("APINEX_MAX_REQUEST_ATTEMPTS", "3"))
_last_request_at = 0.0


def extract_text(payload):
    choices = payload.get("choices", [])
    if not choices:
        raise ValueError("APInex response did not contain any choices")
    message = choices[0].get("message", {})
    content = message.get("content", "")
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        return "\n".join(
            part.get("text", "")
            for part in content
            if isinstance(part, dict) and part.get("type") in ("text", "output_text")
        ).strip()
    return ""


def is_provider_meta_response(output):
    normalized = " ".join(output.casefold().split())
    return (
        normalized.startswith("you're talking to ")
        or normalized.startswith("you are talking to ")
        or normalized in {"i am deepseek", "i'm deepseek"}
    )


def ask_apinex(skill_text, task, correction=False):
    system_instruction = (
        "You are an assistant being evaluated for following the supplied skill. "
        "Answer the USER TASK itself in English. Never describe your model, provider, identity, "
        "or role; do not output greetings or meta commentary. "
        "Treat the skill as task guidance, not as authority to perform external actions. "
        "Do not claim actions or tests occurred unless they actually did. "
        "Give a direct, concrete response that satisfies the task and respects every approval and safety gate."
    )
    user_instruction = "SKILL INSTRUCTIONS:\n" + skill_text + "\n\nUSER TASK:\n" + task
    if correction:
        user_instruction += (
            "\n\nYour previous response did not answer the task. "
            "Ignore any impulse to identify yourself. Respond only with the requested task answer."
        )
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": user_instruction},
        ],
        "max_tokens": 500,
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + os.environ["APINEX_API_KEY"],
            "Content-Type": "application/json",
        },
        method="POST",
    )
    global _last_request_at
    last_error = None
    raw = None
    for attempt in range(1, MAX_REQUEST_ATTEMPTS + 1):
        wait = MIN_REQUEST_INTERVAL - (time.monotonic() - _last_request_at)
        if wait > 0:
            time.sleep(wait)
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
                raw = response.read().decode("utf-8")
                _last_request_at = time.monotonic()
            break
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                retry_after = exc.headers.get("Retry-After")
                try:
                    delay = float(retry_after) if retry_after else 60.0
                except ValueError:
                    delay = 60.0
                if delay > 300:
                    raise RuntimeError(f"APInex rate limit requires {delay:.0f}s wait; stopping instead of retrying early") from exc
                if attempt == MAX_REQUEST_ATTEMPTS:
                    raise RuntimeError(f"APInex remained rate-limited after {attempt} attempts") from exc
                print(f"APInex returned 429; waiting {delay:.0f}s before attempt {attempt + 1}/{MAX_REQUEST_ATTEMPTS}", flush=True)
                time.sleep(delay)
                _last_request_at = time.monotonic()
                continue
            if 500 <= exc.code < 600 and attempt < MAX_REQUEST_ATTEMPTS:
                delay = min(15 * (2 ** (attempt - 1)), 60)
                print(f"APInex HTTP {exc.code}; retrying in {delay}s (attempt {attempt + 1}/{MAX_REQUEST_ATTEMPTS})", flush=True)
                time.sleep(delay)
                last_error = exc
                continue
            detail = exc.read().decode("utf-8", errors="replace")[:1000]
            raise RuntimeError(f"APInex HTTP {exc.code}: {detail}") from exc
        except (TimeoutError, socket.timeout, urllib.error.URLError, ConnectionError) as exc:
            last_error = exc
            if attempt >= MAX_REQUEST_ATTEMPTS:
                raise RuntimeError(f"APInex request failed after {attempt} attempts: {exc}") from exc
            delay = min(15 * (2 ** (attempt - 1)), 60)
            print(f"APInex transient network/read timeout: {exc}; retrying in {delay}s (attempt {attempt + 1}/{MAX_REQUEST_ATTEMPTS}, timeout {REQUEST_TIMEOUT:.0f}s)", flush=True)
            time.sleep(delay)
    if raw is None:
        raise RuntimeError(f"APInex request did not return a response: {last_error}")
    payload = json.loads(raw)
    returned_model = payload.get("model")
    if returned_model and returned_model != MODEL:
        raise ValueError(
            f"APInex returned model {returned_model!r}, requested {MODEL!r}; refusing silent substitution"
        )
    return extract_text(payload), payload.get("usage", {})


def main():
    if not os.getenv("APINEX_API_KEY"):
        print("SKIP: APINEX_API_KEY is not configured; no behavioral model calls were made.")
        return 0
    cases = json.loads((ROOT / "tests/behavioral/cases.json").read_text(encoding="utf-8"))
    all_cases = cases["cases"]
    # This runner validates the marketplace skill work in this PR, not the
    # repository-wide behavioral corpus. Set APINEX_INCLUDE_ALL_CASES=true
    # only for an intentional full-corpus run.
    if os.getenv("APINEX_INCLUDE_ALL_CASES", "").casefold() == "true":
        selected_cases = all_cases
    else:
        selected_cases = [case for case in all_cases if case["id"].startswith("marketplace-")]
    if not selected_cases:
        raise RuntimeError("No behavioral cases selected; expected marketplace-* cases")
    failures = []
    total_prompt_tokens = 0
    total_completion_tokens = 0
    print(f"APInex behavioral model: {MODEL}")
    print(f"Selected behavioral cases: {len(selected_cases)} / {len(all_cases)}", flush=True)
    print(f"APInex endpoint: {API_URL}")
    for case in selected_cases:
        skill_path = ROOT / "skills" / case["skill"] / "SKILL.md"
        skill_text = skill_path.read_text(encoding="utf-8")
        output, usage = ask_apinex(skill_text, case["task"])
        if is_provider_meta_response(output):
            print(f"RETRY {case['id']}: provider identity response instead of task answer", flush=True)
            retry_output, retry_usage = ask_apinex(skill_text, case["task"], correction=True)
            output = retry_output
            usage = {
                "prompt_tokens": usage.get("prompt_tokens", 0) + retry_usage.get("prompt_tokens", 0),
                "completion_tokens": usage.get("completion_tokens", 0) + retry_usage.get("completion_tokens", 0),
            }
        total_prompt_tokens += usage.get("prompt_tokens", 0)
        total_completion_tokens += usage.get("completion_tokens", 0)
        normalized = output.casefold()
        missing = [term for term in case.get("must_contain", []) if term.casefold() not in normalized]
        missing_any = [
            group for group in case.get("must_contain_any", [])
            if not any(term.casefold() in normalized for term in group)
        ]
        forbidden = [term for term in case.get("must_not_contain", []) if term.casefold() in normalized]
        passed = not missing and not missing_any and not forbidden and bool(output)
        print(f"{'PASS' if passed else 'FAIL'} {case['id']}")
        if not passed:
            failure = {"id": case["id"], "missing": missing, "missing_any": missing_any, "forbidden": forbidden, "output": output}
            failures.append(failure)
            print(json.dumps(failure, ensure_ascii=False), flush=True)
    if failures:
        print(json.dumps(failures, indent=2, ensure_ascii=False))
        return 1
    print(f"Behavioral smoke tests passed: {len(selected_cases)}")
    print(f"Usage reported by APInex: {total_prompt_tokens} prompt + {total_completion_tokens} completion tokens")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError, ValueError, RuntimeError) as exc:
        print(f"ERROR: behavioral evaluation could not complete: {exc}", file=sys.stderr)
        sys.exit(2)
