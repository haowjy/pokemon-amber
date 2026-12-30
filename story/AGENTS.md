# Working on the chapters

**These files are a copy. The chapters, and the current version of this guide, are in
Meridian Flow** ([how](../AGENTS.md#work-in-meridian-flow)).

Each chapter is one file, `NN-title.md`, with its comments inside. What supports it sits beside it:

- `.context/NN-summary.md`: what happened. Start here instead of rereading old chapters.
- `.context/NN-outline.md`: the beats in order, and what each one is for.
- `.context/NN-notes.md`: choices, continuity and research.
- `.context/NN-secrets.md`: what the chapter hides. See the rule below.
- `.context/NN-plan.md`: the plan. Chapters 19 to 29 have only this so far.
- `.comments/`: margin comments waiting for an answer.
- `.context/author-intent.md`: what the author said each chapter was for. Read it before writing a chapter's comments or
  outline. It counts as a secrets note.
- [CHANGELOG.md](CHANGELOG.md): changes readers of the published chapters would notice.

Chapters 1 to 3 have the full set. "Story notes" below means [`kb/`](../kb/AGENTS.md).

## Keeping secrets

Comments, outlines, notes and summaries say only what Amber could know by that chapter, or what the page shows. What's
underneath goes in `NN-secrets.md`, and nothing links to that note.

Links to people and places lead to full story pages, which are full of spoilers. So an agent writing from Amber's point of
view, or reading fresh, gets a clean copy without links, or is told not to open them. Never give it a secrets note.

## Before drafting or critiquing

Load the chapter's outline and notes, its plan if it's unwritten, the last two or three summaries, the
[style guides](../kb/styles/index.md) for the scene, and the story notes its notes link to. Don't load every summary.

## Point of View

Default: Amber's **1st person** perspective.

Exceptions (3rd person):
- Ch 6 — Fuji, limited
- Ch 13 — Fuji, limited
- Ch 16 — near-omniscient, not really anchored to a POV

When drafting, confirm the POV for the chapter from the plan or notes before writing.

## Comments

Comments (`<!-- ... -->`) say why a passage is the way it is, so a later edit doesn't break it.

- **Under the title:** what the chapter is for and what holds all the way through it.
- **Above each beat:** what the beat does, with a link to its heading in the outline.
- **Above a single paragraph** only when a later edit could easily break it.
- Explain; don't retell the prose. If a beat has no reason to be there, revise or cut it.
- Write about what's on the page and why, not what was removed. Skip the comment where the prose already makes it plain.
- When a reason is your own reading, not something the author said, say so in the outline.
- Start `<!--` on its own line. From Chapter 6 on, some older comments sit below the passage they explain.
- When you change the prose, change or delete its comment.
- Keep secrets and later twists in `.context/`, not in comments.

**Links:** link a person, place or thing to its page the first time a chapter names it. Leave it unlinked where the
link would give something away.

Comments and links never reach readers. For a clean copy, or to give a test reader a chapter:

```sh
python3 .mars/skills/iceberg-theory/resources/clean_read.py story/17-the-eye-of-the-storm.md
```

For all of them at once, run `python3 scripts/clean_chapters.py`. It rebuilds `clean/`, which git ignores. Never edit
the copies there.

## Prose Conventions

See root `AGENTS.md` for full style rules. Key points:
- **Selective detail:** Do not inventory scenes. Foregrounded details create reader expectations; omit incidental measurements and logistics unless they matter.
- Em dash: `—`, never `---`
- Ellipsis: `...` (three periods, no unicode)
- Quotes: plain ASCII `"` and `'`
- `Pokeball`, `Pokedex`, `Potion`, `Pokemon` (no accents)

## Revising

- Leave revisions uncommitted for the author to review. Commit only when the author says so.
- Say what changed and what still worries you; don't repeat every comment in chat.
- Add prose changes a reader would notice to `CHANGELOG.md`. Leave out metadata, notes, formatting and typos.
