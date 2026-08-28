from pathlib import Path
import subprocess
import unittest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
INIT_SCRIPT = REPOSITORY_ROOT / "router" / "S99wake-api.example"


class RouterInitScriptTests(unittest.TestCase):
    def test_script_parses(self):
        subprocess.run(["sh", "-n", str(INIT_SCRIPT)], check=True)

    def test_stopped_tailscale_is_not_considered_ready(self):
        contents = INIT_SCRIPT.read_text(encoding="utf-8")
        self.assertIn('grep -q "Tailscale is stopped"', contents)
        self.assertIn('"$TAILSCALE_CMD" up', contents)

    def test_failed_initial_start_enters_background_recovery(self):
        contents = INIT_SCRIPT.read_text(encoding="utf-8")
        self.assertIn("recover_and_start", contents)
        self.assertIn("TAILSCALE_RETRY_SECONDS", contents)
        self.assertIn("RECOVERY_PIDFILE", contents)


if __name__ == "__main__":
    unittest.main()
