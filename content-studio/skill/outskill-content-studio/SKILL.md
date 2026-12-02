---
name: outskill-content-studio
description: Plan, script, track and produce LinkedIn and Instagram AI videos for the user's audience of CEOs, founders and AI practitioners, built from what they learned in the Outskill 14-Day AI Sprint. Use whenever the user wants a post or reel about AI, asks what to post next, mentions Outskill sprint material, their content tracker, scripts, B-roll, captions or LinkedIn drafts. Enforces an execution-first format (one real problem, solved in visible steps), a calm executive tone, and a tracked pipeline so nothing gets lost.
---

# Outskill Content Studio

## Start every session
1. Open `content-studio/tracker/STATUS.md` (or run `python3 tracker/track.py board`) and `tracker/learnings.md`. Continue the item in progress before starting anything new.
2. Read `00-brand/brand.md` for the audience, tone and hard rules.
3. Never start work without a tracker ID. Create one with `track.py add`, name every file `C-###_...`, and move the status as the work advances: idea -> scripted -> recorded -> edited -> approved -> published (or archived with a reason in `notes`).

## What a good video is
- **One real problem** a senior leader recognises, solved in **max 3 visible steps**, with the **exact prompt text on screen** so it can be copied.
- A **real presenter or real screen recording**. Text-only cards were tried and rejected (0/10). Do not offer them as the final product.
- Executive tone: calm, precise, no hype, no emoji clutter, no cartoon graphics. Hook must work in 3 seconds and when muted.
- 9:16, 30-45 seconds, captions on, one idea per video.
- Close with a question or "save this". No fake giveaway keywords.

## Source material rules
- Source from the user's own notes in `01-source-material/outskill-14day-sprint/notes/` and their real results.
- Paid course slides and recordings are private (`raw-private/`, git-ignored). Never copy them into scripts, on-screen visuals or public posts. Teach the user's own workflow and credit the course.
- Never log in on the user's behalf and never ask for passwords. They download files and upload them.
- Remove confidential data, company names and other members' names before anything goes on screen.
- No invented statistics or tool claims. If a number is not from the user's own result or a verified source, leave it out.

## Workflow
1. **Pick**: choose a problem from the notes or `02-ideas/idea-bank.md`; ask the user for their real result if missing.
2. **Script**: copy `templates/script.md` to `03-scripts/C-###_slug.md`; fill it; pass the quality gate; set status=scripted.
3. **Produce** (check what the user has available first):
   - Preferred: the user records a 30-40s clip; edit with captions, zooms, screen-recording inserts and prompt overlays (use the talking-video-vfx skill if available).
   - AI-generated presenter/B-roll via Higgsfield; check the credit balance and get a cost quote before generating. Runway: write exact prompts and a shot list for the user to run.
   - Local HTML/ffmpeg renders are only for overlays and captions, not for the whole video.
4. **Review**: render to `05-renders/drafts/`; show the user; on approval move to `final/` and set status=approved.
5. **Publish**: draft the LinkedIn caption (hook line, 3 short steps, one question). Taplio can draft/schedule LinkedIn posts: always get explicit approval before scheduling or publishing. Save to `06-published/C-###_post.md`, set status=published with `post_url`.
6. **Learn**: after 48h log impressions/reactions/comments/shares in the tracker and add one line to `tracker/learnings.md`.

## Tracker commands
```
python3 tracker/track.py add --title "..." --source "Day 03 Claude" --format talking-head
python3 tracker/track.py set C-005 status=scripted script=03-scripts/C-005_slug.md
python3 tracker/track.py list --status idea
python3 tracker/track.py board --write
```

## Before reporting a video "done"
Run the quality gate in the script template. State plainly what was not verified or not possible (for example, tool credits missing). Update the tracker and STATUS.md in the same turn.
