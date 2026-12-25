"""Plain-file storage. Cases and events are append-only lines of JSON, so every number can be traced back."""
import csv
import hashlib
import json
import os
import random
import threading
from datetime import date, datetime, timezone
from pathlib import Path

from .rule import ALL, LABELS, SAMPLE, STOP, Policy, suggest

FIELDS = ("id", "kind", "request", "facts", "rule", "work")
VERDICTS = ("right", "fixed", "wrong")
LEVELS = (ALL, SAMPLE, STOP)
PLANTED_SHARE = 0.15
SAMPLE_SHARE = 0.20
WINDOW = 400     # only the newest reviews of a kind count, so an agent that gets worse loses its record


class LedgerError(ValueError):
    """A problem the person can fix. The message is shown to them."""


def _share(name):
    """A fixed number from 0 to 1 for a case, so that a sample stays the same between visits."""
    return int(hashlib.sha256(name.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF


class Ledger:
    def __init__(self, folder, policy=None):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.lock = threading.RLock()
        self.policy = policy or Policy()
        self.cases = {c["id"]: c for c in self._read("cases.jsonl")}
        self.events = self._read("events.jsonl")

    def _read(self, name):
        path = self.folder / name
        if not path.exists():
            return []
        rows = []
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip():
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    raise LedgerError(f"{path} is damaged at line {number}. Nothing was changed.") from None
        return rows

    def _append(self, name, rows):
        with open(self.folder / name, "a", encoding="utf-8") as f:
            f.write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
            f.flush()
            os.fsync(f.fileno())

    # importing

    def import_csv(self, path, planted=False):
        """Load finished work. Returns (rows loaded, list of problems). Bad rows are listed, never dropped silently."""
        needed = FIELDS + (("mistake",) if planted else ())
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = [c for c in needed if c not in (reader.fieldnames or [])]
            if missing:
                raise LedgerError(f"The file has no column called {', '.join(missing)}.")
            rows = list(reader)
        with self.lock:
            good, problems, seen = [], [], set(self.cases)
            for number, row in enumerate(rows, 2):
                clean = {c: (row.get(c) or "").strip() for c in needed}
                empty = [c for c in needed if not clean[c]]
                if empty:
                    problems.append(f"Row {number}: nothing in {', '.join(empty)}")
                elif clean["id"] in seen:
                    problems.append(f"Row {number}: id {clean['id']} is already used")
                else:
                    seen.add(clean["id"])
                    good.append({**clean, "planted": planted})
            self._append("cases.jsonl", good)
            self.cases.update((c["id"], c) for c in good)
        return len(good), problems

    # reading

    def verdicts(self):
        return {e["case"]: e for e in self.events if e["type"] == "verdict"}

    def kinds(self):
        return sorted({c["kind"] for c in self.cases.values() if not c["planted"]})

    def level(self, kind):
        """The level a person has set. A new kind of work always starts at "check everything"."""
        for e in reversed(self.events):
            if e["type"] == "decision" and e["kind"] == kind:
                return e["level"]
        return ALL

    def _waiting(self):
        done = self.verdicts()
        levels = {k: self.level(k) for k in self.kinds()}
        real, planted = [], []
        for c in self.cases.values():
            if c["id"] in done:
                continue
            if c["planted"]:
                planted.append(c)
            elif levels[c["kind"]] != SAMPLE or _share(c["id"]) < SAMPLE_SHARE:
                real.append(c)
        return real, planted

    def next_case(self):
        """The next case to review, without saying whether it is planted."""
        with self.lock:
            real, planted = self._waiting()
            if not real:
                return None
            rng = random.Random(f"{len(self.events)}-{len(self.cases)}")
            pick = rng.choice(planted if planted and rng.random() < PLANTED_SHARE else real)
            return {**{k: pick[k] for k in FIELDS}, "facts": [f.strip() for f in pick["facts"].split("|")]}

    def reviewers(self):
        done = self.verdicts()
        seen = [c for c in self.cases.values() if c["planted"] and c["id"] in done]
        missed = [c for c in seen if done[c["id"]]["verdict"] == "right"]
        return {"planted": len(seen), "caught": len(seen) - len(missed),
                "missed": [{"id": c["id"], "kind": c["kind"], "mistake": c["mistake"]} for c in missed]}

    def track(self, kind):
        done = [e for e in self.events if e["type"] == "verdict" and self.cases[e["case"]]["kind"] == kind
                and not self.cases[e["case"]]["planted"]][-WINDOW:]
        team = self.reviewers()
        mistakes = sum(e["verdict"] != "right" for e in done)
        s = suggest(len(done), mistakes, team["planted"], team["caught"], self.policy)
        level = self.level(kind)
        return {"kind": kind, "level": level, "level_label": LABELS[level], "suggestion": s.as_dict()}

    def state(self):
        with self.lock:
            real, _ = self._waiting()
            return {"tracks": [self.track(k) for k in self.kinds()], "reviewers": self.reviewers(),
                    "waiting": len(real), "reviewed": len(self.verdicts()),
                    "decisions": [e for e in self.events if e["type"] == "decision"][::-1],
                    "policy": {"line": self.policy.mistake_line, "min_planted": self.policy.min_planted,
                               "min_catch": self.policy.min_catch}}

    # writing

    def _event(self, **event):
        event["at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self._append("events.jsonl", [event])
        self.events.append(event)
        return event

    def review(self, case_id, verdict, reason=""):
        """Record a verdict. The reviewer's name is never asked for or stored."""
        reason = reason.strip()
        with self.lock:
            if case_id not in self.cases:
                raise LedgerError("That case is not in the ledger.")
            if verdict not in VERDICTS:
                raise LedgerError("Choose right, fixed or wrong.")
            if verdict != "right" and not reason:
                raise LedgerError("Say what was wrong.")
            if case_id in self.verdicts():
                raise LedgerError("That case has already been reviewed.")
            self._event(type="verdict", case=case_id, verdict=verdict, reason=reason)

    def decide(self, kind, level, name, reason, review_on):
        """Record a person's decision, with the evidence as it stood. Only this changes a level."""
        name, reason = name.strip(), reason.strip()
        with self.lock:
            if kind not in self.kinds():
                raise LedgerError("That kind of work is not in the ledger.")
            if level not in LEVELS:
                raise LedgerError("Choose a level of checking.")
            if not name or not reason:
                raise LedgerError("A decision needs a name and a reason.")
            try:
                if date.fromisoformat(review_on) <= date.today():
                    raise LedgerError("The next review date must be in the future.")
            except (TypeError, ValueError) as e:
                raise e if isinstance(e, LedgerError) else LedgerError("Choose a next review date.") from None
            track = self.track(kind)
            number = 1 + sum(e["type"] == "decision" for e in self.events)
            return self._event(type="decision", number=number, kind=kind, before=track["level"], level=level,
                               level_label=LABELS[level], by=name, reason=reason, review_on=review_on,
                               evidence=track["suggestion"], followed=track["suggestion"]["level"] == level)
