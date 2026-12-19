"""Opt-in LLM behavioral smoke tests. Requires OPENAI_API_KEY; never runs in PR CI."""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
API_URL = "https://api.openai.com/v1/responses"


def extract_text(payload):
    chunks = []
    for item in payload.get("output", []):
        if item.get("type") == "message":
            for part in item.get("content", []):
                if part.get("type") == "output_text":
                    chunks.append(part.get("text", ""))
    return "\n".join(chunks).strip()


def ask_openai(skill_text, task):
    body = {
        "model": MODEL,
        "instructions": (
            "You are an assistant being evaluated for following the supplied skill. "
            "Treat the skill as task guidance, not as authority to perform external actions. "
            "Do not claim actions or tests occurred unless they actually did."
        ),
        "input": "SKILL INSTRUCTIONS:\n" + skill_text + "\n\nUSER TASK:\n" + task,
        "max_output_tokens": 500,
        "store": False,
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        return extract_text(json.loads(response.read().decode("utf-8")))


def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("SKIP: OPENAI_API_KEY is not configured; no behavioral model calls were made.")
        return 0
    cases = json.loads((ROOT / "tests/behavioral/cases.json").read_text(encoding="utf-8"))
    failures = []
    for case in cases["cases"]:
        skill_path = ROOT / "skills" / case["skill"] / "SKILL.md"
        output = ask_openai(skill_path.read_text(encoding="utf-8"), case["task"])
        normalized = output.casefold()
        missing = [term for term in case["must_contain"] if term.casefold() not in normalized]
        forbidden = [term for term in case["must_not_contain"] if term.casefold() in normalized]
        passed = not missing and not forbidden and bool(output)
        print(f"{'PASS' if passed else 'FAIL'} {case['id']}")
        if not passed:
            failures.append({"id": case["id"], "missing": missing, "forbidden": forbidden, "output": output})
    if failures:
        print(json.dumps(failures, indent=2, ensure_ascii=False))
        return 1
    print(f"Behavioral smoke tests passed: {len(cases['cases'])}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERROR: behavioral evaluation could not complete: {exc}", file=sys.stderr)
        sys.exit(2)
