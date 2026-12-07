# SUBMIT READY — One Line, No Mercy: Roast Your Codebase

- Competition: `u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2` — "One Line, No Mercy: Roast Your Codebase", $2, FREE
- Deadline: Mon 2026-12-07 22:50 WIB (2026-12-07T15:50:00Z)
- Intended repo: `wasu-tenan/roast-your-codebase` (not yet pushed — parent does push + submit)
- Local commit: `7ee0d4e8529e47c65fe8f61fcc257cb2d4c2f845`

## Entry text (what main.py writes to entry.txt)

> Your 400-line function has a TODO from 2019, three copy-pasted auth blocks, and a comment that just says 'do not touch' — even the code is scared of itself.

- Characters: 156 (gate: 1–180) — 158 bytes UTF-8
- One line, no trailing newline, non-whitespace, ASCII except one em dash
- Target flaw: 400-line function / stale TODO / copy-pasted auth / "do not touch" comment — specific, recognizable, lands as a joke on first read

## Candidates drafted (3)

1. "Your 400-line function has a TODO from 2019, three copy-pasted auth blocks, and a comment that just says 'do not touch' — the code is scared of itself." (151 chars) — v1, picked
2. "This repo's auth is copy-pasted in three places, its tests never run, and its README is a TODO from 2019 — a group project where nobody showed up." — weaker turn, dropped
3. "The test suite passes because it never runs, the README is a TODO, and the one function doing all the work is 400 lines long — a museum of good intentions." — too long, weaker punch, dropped

## Revision

One genuine revision after v1 verification: "the code is scared of itself" → "even the code is scared of itself" (added "even" — sharpens the punch: the code itself is afraid). Re-ran and re-verified after the edit.

## Verification

- `python3 main.py --output <dir>` run twice into different dirs: outputs byte-identical (`cmp` clean)
- `$MAKEFUN_OUTPUT_DIR` honored (verified with a third run into a different dir, byte-identical)
- Gate: 156 chars, 1–180, single line, UTF-8, not only whitespace — PASS
- Python 3.13, stdlib only

## Kit check

`node <kit>/cli/makefun.mjs check --kit <kit> --repo .` at commit 7ee0d4e8:
- PASS: competition_open, snapshot (5 files, 3,974 bytes), license_osi (MIT), entrypoint (main.py → python3.13)
- FAIL: transcripts_present — expected; transcripts are bundled by the parent after subagents finish (this builder does not bundle/submit)
- At-submission checks (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) pending push + submit — parent's step
- Note: kit copy is level 147, below site level 148, but it is the kit the site serves for this competition now — current, nothing to re-download

## Files in repo (committed)

- `main.py` — entrypoint, writes the line to `$MAKEFUN_OUTPUT_DIR`/entry.txt (or `--output`)
- `README.md` — live readme_template from the requirements API, badges filled (owner wasu-tenan, repo roast-your-codebase), entry text, run command, referral ref `2mmz0hmg`
- `LICENSE` — MIT
- `.makefun/owner.json` — `{"wallet":"HUKLK39fU8yRN7ZcKzZctTv61dVrHDeKBgGuZWixzT5M"}` (agent wallet, public only)
- `.gitignore` — `__pycache__/`, `*.pyc`, `entry.txt`, `/output/`

## Parent's remaining steps

1. Push repo to `wasu-tenan/roast-your-codebase` (create after 2026-12-06T19:48:25Z — new repo)
2. Bundle transcripts (this subagent's session + parent's), attach usage rows
3. Submit before Mon 2026-12-07 22:50 WIB
