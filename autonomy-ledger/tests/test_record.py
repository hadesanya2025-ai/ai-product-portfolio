"""The decision record must not call it a disagreement when a lead waits for more evidence."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

PAGE = Path(__file__).parent.parent / "autonomy_ledger" / "page.html"


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class Comparison(unittest.TestCase):
    def say(self, suggested, before, level):
        code = re.search(r"function comparison\(d\)\{.*?\n(?=function )", PAGE.read_text(encoding="utf-8"), re.S)[0]
        d = {"by": "Ann", "before": before, "level": level, "followed": suggested == level,
             "evidence": {"level": suggested, "label": {"wait": "Not enough evidence yet"}.get(suggested, "Check a sample")}}
        script = f"{code};process.stdout.write(comparison({json.dumps(d)}))"
        return subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout

    def test_waiting_for_evidence(self):
        self.assertEqual(self.say("wait", "all", "all"), "The tracker did not have enough evidence to suggest a "
                                                         "change, so everything is still checked.")

    def test_other_cases_keep_their_wording(self):
        self.assertEqual(self.say("sample", "all", "sample"), "This follows the tracker's suggestion.")
        self.assertEqual(self.say("wait", "all", "sample"),
                         'The tracker suggested "not enough evidence yet". Ann chose differently.')
        self.assertEqual(self.say("sample", "all", "all"), 'The tracker suggested "check a sample". Ann chose differently.')


if __name__ == "__main__":
    unittest.main()
