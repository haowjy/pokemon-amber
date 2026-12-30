# Pokemon: Ambertwo

A fanfiction about an isekai'd adult consciousness inhabiting Dr. Fuji's clone,
Amber. Grittier and more realistic than canon; draws on the anime, games and manga.

## Work in Meridian Flow

**The story and its notes live in the Meridian Flow Space "Pokemon: Ambertwo"
(`pokemon-ambertwo-2`).** Read and edit them there, through the `meridian-flow` MCP server:
call `space_open` first, then pass the chat ID it returns on every call. Chapters are in
`story/`, story notes in `kb/`. Read the Space's `story/AGENTS.md` before working on a
chapter and its `kb/AGENTS.md` before changing a note.

`story/` and `kb/` in this repo are copies, and nothing syncs them with Flow. Don't read
them for the current story or edit them, except to bring them up to date from Flow. Work in this repo only on what isn't story, such
as `skills/`, `scripts/` and settings. The publishing skill reads the chapters in this
repo, so bring them up to date from Flow before publishing.

**Sub-agents work in Flow too.** Start them with `meridian spawn`, never Flow's own
`spawn` tool. In each brief, give:

- the Space (`pokemon-ambertwo-2`), and that the agent must call `space_open` itself, with
  `agent` set to its own name (`critic`, `reader-sim`), so Flow applies that agent's limits
  (Flow has no `sweeper`: it opens as `kb-lead`);
- the Space paths it needs, and the Work and draft to use if it isn't the live version;
- that if it can't reach Flow it must stop and say so, not fall back to the files here.

Agents that run on Pi can't see Flow yet
([issue](https://github.com/haowjy/meridian-cli/issues/1582)); the spawn's output names what
it runs on. `explorer` always does, so start it with `--harness claude -m haiku`.

If Flow is down, tell the author and wait; don't carry on in the old copies.

**Work on `main`,** not on side branches.

## Writing style

**Rhythm.** Vary sentence length, structure and paragraph shape to follow the
emotional movement of the scene and the impact of each beat, on purpose rather than
as a pattern.

**Purposeful prose.** Every word, line, action and paragraph serves the narrative,
tone, character, chapter or current beat; cut anything without a specific purpose.
Record useful line-level reasoning in HTML comments in the chapter.

**Humor** is deadpan: describe ridiculous situations in the same serious,
matter-of-fact voice as everything else and let the incongruity carry it. Never
announce, explain or emphasize the joke.

**Hedging.** Cut habitual qualifiers (`probably`, `kind of`, `maybe`) unless the
uncertainty itself matters.

**Dialogue.** Distinguish speakers by their priorities, information choices, syntax
and actions under pressure, not by repeated verbal tics or stock gestures. Use an
action beat when the action changes the exchange, reveals information or reorients
the reader.

**Tonal range.** Under pressure or grief: shorter sentences, concrete sensory detail,
restrained figurative language. Lighter scenes may run longer and more playful. Let
tone shift in the prose without announcing it.

**Section breaks** are kaomoji, such as `\[@.@]/`, `\[^.^]/` or `-[?.?]-`, where a
visible scene break is needed.

**Punctuation.** Em dash `—`, never `---`; ellipsis `...`, never `…`; plain ASCII `"` and `'`;
italics for names, emphasis and emotionally charged direct thought.

**Spelling.** `Pokeball`, `Pokedex`, `Potion`, `Pokemon`.

## Links in repo docs

Use relative Markdown links inside the repo, in chapters too: publishing removes them.
Never link a local path outside it; use a web address.

## Talking with the author

Be harsh and critical when evaluating ideas, and support each critique with specific
examples; search the web if needed.

When planning future story content, answer worldbuilding and mechanics questions
directly, present options without advocating for one, and ask clarifying questions
before building on an idea. Don't invent character dialogue or psychology unless
asked, suggest plot beats or scene structures unprompted, or build scenarios from
assumptions. Ask "What tone do you want for the confrontation?" rather than writing
"Here's how the confrontation should go...".
