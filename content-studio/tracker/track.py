#!/usr/bin/env python3
"""Tiny content tracker. Source of truth: content-tracker.csv (stdlib only)."""
import argparse, csv, datetime, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
CSV = HERE / "content-tracker.csv"
STATUS_MD = HERE / "STATUS.md"
STAGES = ["idea", "scripted", "recorded", "edited", "approved", "published", "archived"]
FIELDS = ["id", "title", "status", "source", "format", "hook", "script", "render",
          "post_url", "published_date", "impressions", "reactions", "comments",
          "shares", "notes", "created", "updated"]

def load():
    if not CSV.exists():
        return []
    with CSV.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save(rows):
    with CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

def today():
    return datetime.date.today().isoformat()

def next_id(rows):
    nums = [int(r["id"][2:]) for r in rows if r["id"].startswith("C-") and r["id"][2:].isdigit()]
    return "C-%03d" % (max(nums, default=0) + 1)

def cmd_add(a):
    rows = load()
    row = {k: "" for k in FIELDS}
    row.update(id=next_id(rows), title=a.title, status="idea", source=a.source or "",
               format=a.format or "", hook=a.hook or "", created=today(), updated=today())
    rows.append(row); save(rows)
    print("added", row["id"], "-", row["title"])

def cmd_set(a):
    rows = load()
    row = next((r for r in rows if r["id"] == a.id), None)
    if not row:
        sys.exit("no such id: " + a.id)
    for pair in a.pairs:
        if "=" not in pair:
            sys.exit("use field=value, got: " + pair)
        k, v = pair.split("=", 1)
        if k not in FIELDS or k in ("id", "created"):
            sys.exit("bad field: " + k)
        if k == "status" and v not in STAGES:
            sys.exit("status must be one of: " + ", ".join(STAGES))
        row[k] = v
    row["updated"] = today(); save(rows)
    print("updated", a.id)

def cmd_list(a):
    for r in load():
        if a.status and r["status"] != a.status:
            continue
        print("%-6s %-10s %s  [%s]" % (r["id"], r["status"], r["title"], r["source"]))

def board_text():
    rows = load()
    out = ["# Content status", "", "_Updated %s_" % today(), ""]
    for s in STAGES:
        items = [r for r in rows if r["status"] == s]
        out.append("## %s (%d)" % (s, len(items)))
        out += ["- %s %s%s" % (r["id"], r["title"], (" - " + r["notes"]) if r["notes"] else "") for r in items] or ["- (none)"]
        out.append("")
    return "\n".join(out)

def cmd_board(a):
    text = board_text()
    if a.write:
        STATUS_MD.write_text(text, encoding="utf-8"); print("wrote", STATUS_MD)
    else:
        print(text)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("add"); s.add_argument("--title", required=True)
    s.add_argument("--source"); s.add_argument("--format"); s.add_argument("--hook"); s.set_defaults(f=cmd_add)
    s = sub.add_parser("set"); s.add_argument("id"); s.add_argument("pairs", nargs="+"); s.set_defaults(f=cmd_set)
    s = sub.add_parser("list"); s.add_argument("--status", choices=STAGES); s.set_defaults(f=cmd_list)
    s = sub.add_parser("board"); s.add_argument("--write", action="store_true"); s.set_defaults(f=cmd_board)
    a = p.parse_args(); a.f(a)

if __name__ == "__main__":
    main()
