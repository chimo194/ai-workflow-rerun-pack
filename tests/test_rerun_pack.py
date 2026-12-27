import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "rerun_pack.py"
DEMO = ROOT / "examples" / "classify-demo"

class PackCliTests(unittest.TestCase):
    def run_cli(self, command, pack):
        return subprocess.run([sys.executable, str(CLI), command, str(pack)], capture_output=True, text=True)

    def test_verify_and_replay_recorded_response(self):
        verify = self.run_cli("verify", DEMO)
        self.assertEqual(verify.returncode, 0, verify.stderr)
        self.assertIn("4 hashed files", verify.stdout)
        replay = self.run_cli("replay", DEMO)
        self.assertEqual(replay.returncode, 0, replay.stderr)
        self.assertEqual(replay.stdout, "neutral\n")

    def test_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            copy = Path(td) / "pack"
            shutil.copytree(DEMO, copy)
            (copy / "input.txt").write_text("changed\n", encoding="utf-8")
            result = self.run_cli("verify", copy)
            self.assertEqual(result.returncode, 2)
            self.assertIn("SHA-256 mismatch for input.txt", result.stderr)

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            pack = Path(td)
            manifest = {"format":"ai-workflow-rerun-pack/v1", "run_id":"bad", "files":{"../outside":"0"}}
            (pack / "run.json").write_text(json.dumps(manifest), encoding="utf-8")
            result = self.run_cli("verify", pack)
            self.assertEqual(result.returncode, 2)
            self.assertIn("unsafe or reserved file path", result.stderr)

if __name__ == "__main__":
    unittest.main()
