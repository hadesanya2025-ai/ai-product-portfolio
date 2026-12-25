"""The browser demo has its own copy of the rule. This checks that both copies always agree."""
import json
import random
import shutil
import subprocess
import unittest
from pathlib import Path

from autonomy_ledger.rule import suggest

API = Path(__file__).parent.parent / "demo" / "browser_api.js"


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class Same(unittest.TestCase):
    def test_both_copies_of_the_rule_agree(self):
        rng = random.Random(5)
        counts = [[0, 0, 0, 0], [300, 1, 40, 40]]
        for _ in range(600):
            n, m = rng.randint(0, 400), rng.randint(0, 80)
            counts.append([n, int(n * rng.random() ** 4), m, int(m * (1 - rng.random() ** 4))])
        script = API.read_text() + f";console.log(JSON.stringify({json.dumps(counts)}.map(c=>suggest(...c))))"
        out = json.loads(subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout)
        levels = set()
        for c, js in zip(counts, out):
            py = suggest(*c).as_dict()
            levels.add(py["level"])
            self.assertEqual((py["level"], py["label"]), (js["level"], js["label"]), c)
            self.assertAlmostEqual(py["low"], js["low"], 6)
            self.assertAlmostEqual(py["high"], js["high"], 6)
        self.assertEqual(levels, {"sample", "all", "stop", "wait"})


if __name__ == "__main__":
    unittest.main()
