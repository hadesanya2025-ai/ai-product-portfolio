import argparse
import csv
import random
import sys
from pathlib import Path

from . import demo, simulate
from .server import make_server
from .store import FIELDS, Ledger, LedgerError


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fields)
        writer.writeheader()
        writer.writerows(rows)


def load_demo(folder, reviews):
    """Fill a new folder with invented cases, and optionally a simulated reviewer's verdicts."""
    folder = Path(folder)
    if (folder / "cases.jsonl").exists():
        raise LedgerError(f"{folder} already holds a ledger. Choose another folder with --data.")
    work, planted, key = demo.build()
    folder.mkdir(parents=True, exist_ok=True)
    write_csv(folder / "demo-work.csv", work, FIELDS)
    write_csv(folder / "demo-planted.csv", planted, FIELDS + ("mistake",))
    ledger = Ledger(folder)
    ledger.import_csv(folder / "demo-work.csv")
    ledger.import_csv(folder / "demo-planted.csv", planted=True)
    rng = random.Random(3)
    for _ in range(reviews):
        case = ledger.next_case()
        if case is None:
            break
        noticed = key[case["id"]] and rng.random() < 0.95
        ledger.review(case["id"], "fixed" if noticed else "right", key[case["id"]] if noticed else "")
    return ledger


def main(argv=None):
    parser = argparse.ArgumentParser(prog="autonomy-ledger", description="How much checking does an agent still need?")
    parser.add_argument("--data", default="ledger-data", help="folder for the plain files (default: ledger-data)")
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("demo", help="fill a new folder with invented telecoms billing disputes")
    p.add_argument("--reviews", type=int, default=0, help="also add this many verdicts from a simulated reviewer")
    p = commands.add_parser("import", help="load finished work from a CSV file")
    p.add_argument("file")
    p.add_argument("--planted", action="store_true", help="the file holds planted mistakes")
    p = commands.add_parser("serve", help="open the page on this computer")
    p.add_argument("--port", type=int, default=8780)
    p = commands.add_parser("simulate", help="test the rule on agents whose true mistake rate is known")
    p.add_argument("--runs", type=int, default=2000)
    args = parser.parse_args(argv)
    try:
        if args.command == "demo":
            ledger = load_demo(args.data, args.reviews)
            print(f"Loaded {len(ledger.cases)} invented cases into {args.data}, {len(ledger.verdicts())} reviewed.")
        elif args.command == "import":
            count, problems = Ledger(args.data).import_csv(args.file, args.planted)
            print(f"Loaded {count} rows. {len(problems)} not loaded.")
            print("\n".join(problems))
        elif args.command == "simulate":
            rows = simulate.run(args.runs)
            print(simulate.table(rows))
            return 0 if all(r["passed"] is not False for r in rows) else 1
        else:
            server = make_server(Ledger(args.data), args.port)
            print(f"Open http://127.0.0.1:{args.port} (Ctrl+C to stop)")
            server.serve_forever()
    except (LedgerError, OSError) as e:
        print(e, file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
