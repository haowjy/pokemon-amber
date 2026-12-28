# Working on the chapters

**These files are a copy. Edit the chapters in Meridian Flow** ([how](../AGENTS.md#working-in-meridian-flow)).

Each chapter is one file, `NN-title.md`, with its comments inside. What supports it sits beside it:

- `.context/NN-summary.md`: what happened. Start here instead of rereading old chapters.
- `.context/NN-notes.md`: craft notes, research, decisions, and links to the story notes each scene needs.
- `.context/NN-plan.md`: the plan. Chapters 19 to 29 have only this so far.
- `.comments/`: margin comments waiting for an answer.
- [CHANGELOG.md](CHANGELOG.md): changes readers of the published chapters would notice.

"Story notes" below means the KB, which root `AGENTS.md` says how to find.

## Before drafting or critiquing

Load the chapter's notes, its plan if it's unwritten, the last two or three summaries, the
[style guides][styles] for the scene, and the story notes its notes link to. Don't load every summary.

## Point of View

Default: Amber's **1st person** perspective.

Exceptions (3rd person):
- Ch 6 — Fuji, limited
- Ch 13 — Fuji, limited
- Ch 16 — near-omniscient, not really anchored to a POV

When drafting, confirm the POV for the chapter from the plan or notes before writing.

## Comments

Comments (`<!-- ... -->`) say why a passage is the way it is, so a later edit doesn't break it.

- Write one for a choice worth protecting. Explain what it does; don't retell the prose. If a line has no
  reason to be there, revise or cut it.
- Start `<!--` on its own line, above the beat it explains. Many older comments sit below theirs.
- When you change the prose, change or delete its comment.
- Keep secrets and later twists in `.context/`, not in comments.

Comments never reach readers. For a clean copy, or to give a test reader a chapter:

```sh
python3 .mars/skills/iceberg-theory/resources/clean_read.py story/17-the-eye-of-the-storm.md
```

## Prose Conventions

See root `AGENTS.md` for full style rules. Key points:
- **Selective detail:** Do not inventory scenes. Foregrounded details create reader expectations; omit incidental measurements and logistics unless they matter.
- Em dash: `---` (three hyphens)
- Ellipsis: `...` (three periods, no unicode)
- Quotes: plain ASCII `"` and `'`
- `Pokeball`, `Pokedex`, `Potion`, `Pokemon` (no accents)

## Revising

- Leave revisions uncommitted for the author to review. Commit only when the author says so.
- Say what changed and what still worries you; don't repeat every comment in chat.
- Add prose changes a reader would notice to `CHANGELOG.md`. Leave out metadata, notes, formatting and typos.

[styles]: https://github.com/haowjy/writing-kb/blob/main/pokemon-amber/kb/styles/index.md
