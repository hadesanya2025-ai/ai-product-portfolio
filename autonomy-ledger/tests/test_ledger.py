import csv
import json
import random
import tempfile
import threading
import unittest
from datetime import date, timedelta
from http.client import HTTPConnection
from pathlib import Path

from autonomy_ledger import demo, simulate
from autonomy_ledger.__main__ import load_demo, main, write_csv
from autonomy_ledger.rule import ALL, SAMPLE, STOP, WAIT, lower, suggest, upper
from autonomy_ledger.server import make_server
from autonomy_ledger.store import FIELDS, Ledger, LedgerError

LATER = (date.today() + timedelta(days=30)).isoformat()


def row(name, kind="Late fee", **more):
    return {"id": name, "kind": kind, "request": "r", "facts": "a | b", "rule": "u", "work": "w", **more}


class Rule(unittest.TestCase):
    def test_bounds_match_published_values(self):
        # Exact binomial bounds: 59 clean checks give 5%; 2 in 20 gives 1.2% to 31.7% (two-sided 95%).
        self.assertAlmostEqual(upper(59, 0, .05), .0495, 3)
        self.assertAlmostEqual(upper(20, 2, .025), .317, 3)
        self.assertAlmostEqual(lower(20, 2, .025), .0123, 3)

    def test_long_records_do_not_overflow(self):
        self.assertAlmostEqual(upper(20000, 10000, .025), .507, 2)

    def test_edges(self):
        self.assertEqual((upper(0, 0, .05), lower(0, 0, .05), upper(5, 5, .05), lower(5, 0, .05)), (1, 0, 1, 0))

    def test_levels(self):
        self.assertEqual(suggest(300, 1, 40, 40).level, SAMPLE)
        self.assertEqual(suggest(300, 1, 19, 19).level, WAIT, "too few planted mistakes")
        self.assertEqual(suggest(300, 1, 40, 20).level, ALL, "weak reviewers")
        self.assertEqual(suggest(20, 0, 40, 40).level, WAIT, "a short clean record")
        self.assertEqual(suggest(100, 15, 40, 40).level, ALL)
        self.assertEqual(suggest(100, 40, 0, 0).level, STOP)
        self.assertEqual(suggest(0, 0, 0, 0).level, WAIT)

    def test_impossible_counts_are_refused(self):
        with self.assertRaises(ValueError):
            suggest(5, 6, 0, 0)

    def test_simulation_catches_a_rule_that_trusts_too_easily(self):
        from autonomy_ledger.rule import Policy
        rng = random.Random(1)
        loose = Policy(mistake_line=.15, min_planted=5)
        hits = sum(simulate.first_trust(rng, .10, .95, 400, loose) is not None for _ in range(60))
        self.assertGreater(hits / 60, .5)


class Demo(unittest.TestCase):
    def test_a_wrong_answer_always_differs_from_the_right_one(self):
        for kind in demo.KINDS:
            for seed in range(500):
                right, mistakes = demo._parts(kind, random.Random(seed))[3:]
                for refund, why in mistakes:
                    self.assertNotEqual(refund, right, (kind, seed))
                    self.assertTrue(why)


class Store(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.path = Path(self.dir.name)
        self.ledger = Ledger(self.path / "data")

    def load(self, rows, planted=False):
        write_csv(self.path / "x.csv", rows, FIELDS + (("mistake",) if planted else ()))
        return self.ledger.import_csv(self.path / "x.csv", planted)

    def test_bad_rows_are_listed(self):
        count, problems = self.load([row("1"), row("1"), row("2", work=""), row("3")])
        self.assertEqual(count, 2)
        self.assertEqual(problems, ["Row 3: id 1 is already used", "Row 4: nothing in work"])

    def test_missing_column(self):
        (self.path / "y.csv").write_text("id,kind\n1,a\n")
        with self.assertRaisesRegex(LedgerError, "request"):
            self.ledger.import_csv(self.path / "y.csv")

    def test_planted_cases_are_hidden_and_never_count_for_the_agent(self):
        self.load([row(f"a{i}") for i in range(60)])
        self.load([row(f"p{i}", mistake="m") for i in range(60)], planted=True)
        while (c := self.ledger.next_case()):
            self.assertEqual(set(c), set(FIELDS))
            self.ledger.review(c["id"], "fixed" if c["id"][0] == "p" else "right", "x")
        track = self.ledger.track("Late fee")["suggestion"]
        self.assertEqual((track["reviews"], track["mistakes"]), (60, 0))
        self.assertGreater(track["planted"], 0)
        self.assertEqual(track["planted"], track["caught"])

    def test_review_rules(self):
        self.load([row("1")])
        for args in (("1", "wrong", " "), ("1", "maybe", ""), ("9", "right", "")):
            with self.assertRaises(LedgerError):
                self.ledger.review(*args)
        self.ledger.review("1", "right")
        with self.assertRaisesRegex(LedgerError, "already"):
            self.ledger.review("1", "right")

    def test_only_a_named_decision_changes_a_level_and_it_can_be_reversed(self):
        self.load([row(str(i)) for i in range(200)])
        for args in (("Late fee", SAMPLE, "", "why", LATER), ("Late fee", SAMPLE, "Ann", "", LATER),
                     ("Late fee", WAIT, "Ann", "why", LATER), ("Late fee", SAMPLE, "Ann", "why", "2020-01-01"),
                     ("Other", SAMPLE, "Ann", "why", LATER), ("Late fee", SAMPLE, "Ann", "why", "soon")):
            with self.assertRaises(LedgerError):
                self.ledger.decide(*args)
        self.assertEqual(self.ledger.level("Late fee"), ALL)
        event = self.ledger.decide("Late fee", SAMPLE, "Ann", "why", LATER)
        self.assertFalse(event["followed"])
        self.assertTrue(20 < self.ledger.state()["waiting"] < 60)
        self.ledger.decide("Late fee", ALL, "Ann", "back", LATER)
        self.assertEqual(self.ledger.state()["waiting"], 200)

    def test_everything_survives_a_restart(self):
        self.load([row("1"), row("2")])
        self.ledger.review("1", "wrong", "bad")
        self.assertEqual(Ledger(self.path / "data").state(), self.ledger.state())

    def test_damaged_file_is_reported(self):
        (self.path / "data" / "events.jsonl").write_text("{oops\n")
        with self.assertRaisesRegex(LedgerError, "line 1"):
            Ledger(self.path / "data")

    def test_demo_will_not_overwrite(self):
        load_demo(self.path / "demo", 0)
        self.assertEqual(main(["--data", str(self.path / "demo"), "demo"]), 1)

    def test_two_hundred_rows_load(self):
        work, _, _ = demo.build(real=200, planted=1)
        self.assertEqual(self.load(work), (200, []))


class Web(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.server = make_server(load_demo(self.dir.name + "/d", 0), 0)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def call(self, path, body=None, **headers):
        c = HTTPConnection("127.0.0.1", self.server.server_address[1])
        self.addCleanup(c.close)
        c.request("POST" if body is not None else "GET", path, body and json.dumps(body),
                  {"Content-Type": "application/json", **headers} if body else headers)
        r = c.getresponse()
        return r.status, r.read().decode()

    def test_other_sites_are_refused(self):
        self.assertEqual(self.call("/api/state", Host="evil.example")[0], 403)
        self.assertEqual(self.call("/api/review", {"id": "1"}, Origin="http://evil.example")[0], 403)

    def test_next_case_does_not_reveal_planted_mistakes(self):
        case = json.loads(self.call("/api/next")[1])["case"]
        self.assertNotIn("planted", case)
        self.assertNotIn("mistake", case)

    def test_bad_requests(self):
        self.assertEqual(self.call("/api/review", {"id": 1})[0], 400)
        self.assertEqual(self.call("/api/review", ["x"])[0], 400)
        self.assertEqual(self.call("/nothing")[0], 404)

    def test_a_decision_is_kept_with_its_evidence(self):
        status, _ = self.call("/api/decide", {"kind": "Late fee", "level": "all", "name": "Ann",
                                              "reason": "Too early", "review_on": LATER})
        self.assertEqual(status, 200)
        kept = json.loads(self.call("/api/state")[1])["decisions"][0]
        self.assertEqual((kept["by"], kept["reason"], kept["evidence"]["reviews"]), ("Ann", "Too early", 0))


if __name__ == "__main__":
    unittest.main()
