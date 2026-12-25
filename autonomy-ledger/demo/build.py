"""Build the shareable demo: one page, invented cases, no server. Usage: python3 -m demo.build OUTPUT.html"""
import json
import sys
import tempfile
from pathlib import Path

from autonomy_ledger.__main__ import load_demo
from autonomy_ledger.store import _share

HERE = Path(__file__).parent
NOTICE = ("This is a demo with invented customers and an invented agent. 420 checks are already filled in by a simulated "
          "reviewer. Anything you enter disappears when you reload.")

ABOUT = ("A working demo of a review tool for AI agents. It shows how much checking each kind of agent work still needs, "
         "tests reviewers with planted mistakes, and records a team lead's decisions. All billing cases are invented.")


def build(reviews=420):
    with tempfile.TemporaryDirectory() as folder:
        ledger = load_demo(folder + "/d", reviews)
    data = {"cases": [{**c, "share": round(_share(c["id"]), 4)} for c in ledger.cases.values()],
            "verdicts": [[k, v["verdict"]] for k, v in ledger.verdicts().items()]}
    page = (HERE.parent / "autonomy_ledger" / "page.html").read_text(encoding="utf-8")
    start = page.index("async function api(")
    end = page.index("\n", start)
    # "<" is written as an escape so that no case text can close the script element.
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    code = (HERE / "browser_api.js").read_text(encoding="utf-8")
    page = page[:start] + f"{code}\nconst api=makeApi({blob});" + page[end:]
    # A shared page cannot print, and the track records are the best place for a visitor to start.
    button = ',\n el("button",{class:"noprint",onclick:()=>print()},"Print or save as PDF")]'
    fallback = 'hash.split("-"):["review"]'
    for old, new in ((button, "]"), (fallback, 'hash.split("-"):["track"]'),
                     ("</title>", f'</title>\n<meta name="claude:search" content="{ABOUT}">')):
        if page.count(old) != 1:
            raise SystemExit(f"page.html changed and the demo needs updating: {old!r}")
        page = page.replace(old, new)
    return page.replace('<main id="main"', f'<p class="soft noprint" style="max-width:920px;margin:20px auto -12px;'
                        f'padding:0 24px">{NOTICE}</p>\n<main id="main"', 1)


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(build(), encoding="utf-8")
