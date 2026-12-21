import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/feature-flow/skills/model-delegation/scripts"))
import usage


class DelegationReportTests(unittest.TestCase):
    def test_reads_english_and_historical_report_notes(self):
        thread_id = "12345678-1234-1234-1234-123456789abc"
        event = {
            "type": "event_msg",
            "timestamp": "2026-12-21T10:00:00Z",
            "payload": {
                "type": "task_complete",
                "turn_id": "turn-1",
                "last_agent_message": "\n".join([
                    "**Delegation** GPT-6 Luna · caller mapping · adopted",
                    "**Delega** GPT-6 Luna · historical report · adopted",
                    "An ordinary line that is not a delegation report.",
                ]),
            },
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sessions = root / "sessions"
            sessions.mkdir()
            (sessions / f"rollout-fixture-{thread_id}.jsonl").write_text(
                json.dumps(event) + "\n", encoding="utf-8"
            )
            turns = usage.read_turns(root, thread_id)
        self.assertEqual(turns["turn-1"].status, "completed")
        self.assertEqual(turns["turn-1"].notes, [
            "GPT-6 Luna · caller mapping · adopted",
            "GPT-6 Luna · historical report · adopted",
        ])


if __name__ == "__main__":
    unittest.main()
