"""Deterministic integration and security tests for continuous-learning-v2."""

import importlib.util
import json
import os
import shutil
import sys
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
CLV2 = ROOT / "skills" / "continuous-learning-v2"
OBSERVE = CLV2 / "hooks" / "observe.sh"
OBSERVER_LOOP = CLV2 / "agents" / "observer-loop.sh"
START_OBSERVER = CLV2 / "agents" / "start-observer.sh"
MIGRATE = CLV2 / "scripts" / "migrate-homunculus.sh"
CLI_PATH = CLV2 / "scripts" / "instinct-cli.py"

_SPEC = importlib.util.spec_from_file_location("clv2_instinct_cli", CLI_PATH)
_CLI = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
sys.modules[_SPEC.name] = _CLI
_SPEC.loader.exec_module(_CLI)


@unittest.skipUnless(shutil.which("bash"), "bash is required")
class ObservationHookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_observer(self, *, observation_enabled, payload):
        home = self.root / "home"
        home.mkdir(exist_ok=True)
        data_dir = self.root / "private-data"
        config = self.root / "config.json"
        config.write_text(json.dumps({
            "version": "2.2",
            "observation": {"enabled": observation_enabled},
            "observer": {"enabled": False},
        }), encoding="utf-8")
        env = os.environ.copy()
        env.update({
            "HOME": str(home),
            "CLV2_HOMUNCULUS_DIR": str(data_dir),
            "CLV2_CONFIG": str(config),
            "CLAUDE_CODE_ENTRYPOINT": "cli",
            "ECC_HOOK_PROFILE": "standard",
            "ECC_SKIP_OBSERVE": "0",
        })
        result = subprocess.run(
            ["bash", str(OBSERVE)],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            env=env,
            timeout=15,
            check=False,
        )
        return result, data_dir

    def test_observation_disabled_by_default_creates_no_project_data(self):
        project = self.root / "repo"
        project.mkdir()
        payload = {
            "hook_event_name": "PostToolUse",
            "tool_name": "Read",
            "tool_input": {"file_path": str(project / "README.md")},
            "tool_response": "private sample",
            "cwd": str(project),
        }
        result, data_dir = self.run_observer(observation_enabled=False, payload=payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(list(data_dir.rglob("observations.jsonl")) if data_dir.exists() else [])

    @unittest.skipUnless(shutil.which("git"), "git is required for project detection")
    def test_opted_in_observation_is_redacted_and_private(self):
        project = self.root / "repo"
        project.mkdir()
        subprocess.run(["git", "init", str(project)], check=True, capture_output=True)
        payload = {
            "hook_event_name": "PostToolUse",
            "tool_name": "Read",
            "tool_input": {"file_path": str(project / "README.md")},
            "tool_response": {"api_key": "abcdefgh12345678"},
            "cwd": str(project),
        }
        result, data_dir = self.run_observer(observation_enabled=True, payload=payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        files = list(data_dir.rglob("observations.jsonl"))
        self.assertEqual(len(files), 1)
        saved = files[0].read_text(encoding="utf-8")
        self.assertNotIn("abcdefgh12345678", saved)
        self.assertIn("[REDACTED]", saved)
        if os.name != "nt":
            self.assertEqual(stat.S_IMODE(files[0].stat().st_mode), 0o600)
            self.assertEqual(stat.S_IMODE(files[0].parent.stat().st_mode), 0o700)

    def test_oversized_hook_payload_is_dropped_before_project_creation(self):
        project = self.root / "repo"
        project.mkdir()
        payload = {
            "hook_event_name": "PostToolUse",
            "tool_name": "Read",
            "tool_input": {"large": "x" * 70000},
            "cwd": str(project),
        }
        result, data_dir = self.run_observer(observation_enabled=True, payload=payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(list(data_dir.rglob("observations.jsonl")) if data_dir.exists() else [])

    def test_migration_defaults_to_dry_run(self):
        home = self.root / "home"
        old = home / ".claude" / "homunculus"
        old.mkdir(parents=True)
        (old / "keep.yaml").write_text("id: keep\n", encoding="utf-8")
        new_data = self.root / "xdg"
        env = os.environ.copy()
        env.update({"HOME": str(home), "XDG_DATA_HOME": str(new_data)})
        result = subprocess.run(
            ["bash", str(MIGRATE)],
            text=True,
            capture_output=True,
            env=env,
            timeout=10,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("DRY RUN", result.stdout)
        self.assertTrue((old / "keep.yaml").exists())
        self.assertFalse((new_data / "ecc-homunculus").exists())

    def test_modified_shell_scripts_pass_bash_syntax_check(self):
        for script in (OBSERVE, OBSERVER_LOOP, START_OBSERVER, MIGRATE):
            with self.subTest(script=script.name):
                result = subprocess.run(
                    ["bash", "-n", str(script)],
                    text=True,
                    capture_output=True,
                    timeout=10,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)


class ImportSafetyTests(unittest.TestCase):
    def test_remote_import_rejects_credentials_query_fragment_and_bad_port(self):
        urls = (
            "https://user:password@example.com/instincts.yaml",
            "https://example.com/instincts.yaml?token=secret",
            "https://example.com/instincts.yaml#private-fragment",
            "https://example.com:invalid/instincts.yaml",
        )
        for url in urls:
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    _CLI._validate_import_url(url)

    def test_remote_import_does_not_follow_redirects(self):
        handler = _CLI._NoRedirectHandler()
        self.assertIsNone(handler.redirect_request(
            object(), None, 302, "Found", {}, "https://internal.example/private"
        ))

    def test_local_import_path_rejects_direct_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target.yaml"
            target.write_text("id: safe\n", encoding="utf-8")
            link = root / "linked.yaml"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("symlink creation is not available on this platform")
            with self.assertRaisesRegex(ValueError, "Symbolic-link"):
                _CLI._validate_file_path(str(link), must_exist=True)


if __name__ == "__main__":
    unittest.main()
