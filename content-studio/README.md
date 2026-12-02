# Content Studio: LinkedIn + Instagram AI content

One place for every idea, script, asset, render and post, with a tracker so nothing gets lost.

## Folder map
| Folder | Holds |
|---|---|
| `00-brand/` | Voice, audience, visual rules, hard rules (read first) |
| `01-source-material/outskill-14day-sprint/notes/` | YOUR own notes per sprint day (`day-01.md` ...). `raw-private/` is for paid PDFs/slides: stays local, git-ignored |
| `02-ideas/` | `idea-bank.md`: every raw idea, one line each |
| `03-scripts/` | One file per video: `C-001_short-title.md` (from `templates/script.md`) |
| `04-assets/` | `raw-clips/` (your recordings), `broll/`, `graphics/`, `audio/` |
| `05-renders/` | `drafts/` for review, `final/` for approved files |
| `06-published/` | Final post copy + links + results: `C-001_post.md` |
| `templates/` | Script and post templates |
| `tracker/` | `content-tracker.csv` (source of truth), `track.py`, `STATUS.md`, `learnings.md` |
| `skill/` | The Claude skill (zip and add to Claude for permanent use) |

## The pipeline (every video moves left to right)
`idea` -> `scripted` -> `recorded` -> `edited` -> `approved` -> `published` (or `archived` with a reason)

## Daily commands
```bash
python3 tracker/track.py add --title "Summarise a 40-page report" --source "Day 03 Claude" --format talking-head
python3 tracker/track.py set C-002 status=scripted script=03-scripts/C-002_report-brief.md
python3 tracker/track.py list --status scripted
python3 tracker/track.py board --write      # refreshes tracker/STATUS.md
```
Rule: **no work without an ID.** Every file name starts with its ID (`C-002_...`).

## One-video checklist
1. Pick one real problem from your sprint notes (02-ideas -> add to tracker).
2. Write the script from `templates/script.md`; pass its quality gate.
3. Record your clip (or generate presenter/B-roll) into `04-assets/`.
4. Edit -> `05-renders/drafts/`; you approve -> `final/`.
5. Post, then log link + numbers in `06-published/` and the tracker.
6. Add one line to `tracker/learnings.md`.
