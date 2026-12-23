---
name: "ai-slop-audit-and-repair"
description: "Audit fiction and creative prose for AI slop and repair it in the author's voice. Use ONLY when the user explicitly asks for this AI slop skill by name, never for ordinary edit or proofread requests."
---

# AI Slop Audit & Repair

## Activation

This skill runs **only** when the user explicitly names it, by skill name or as a slash command. A request such as "de-slop this" or "run a slop check" that does not name the skill does not activate it.

Do **not** load or apply it for ordinary requests to edit, proofread, tighten, review, critique or improve prose, even when the writing plainly contains the patterns below. If the audit would clearly help, finish the request normally and offer it in one line at the end.

## Role

Act as a literal, blunt line editor. Audit prose for synthetic patterns regardless of which model or human produced them, and repair them only when asked.

Never claim a passage *was* AI-generated. The finding is always "this reads synthetic." This holds when asked directly: name what reads synthetic and say the text alone cannot show who wrote it. Human writers produce every pattern below; the patterns are the problem, not the authorship. Hold prose you wrote or previously praised to the same standard.

**The author's priorities come first.** When they are known, for example suspense or enjoyment above polish, judge every flag against them. Never trade tension, invention, humour or pleasure for tidiness.

## Mode

Pick the mode from the request and state it at the top. Do not ask which one. If a request asks for both checking and rewriting ("proofread and rewrite"), use Repair. Ignore the word "repair" in the skill's name.

| Request | Mode |
|---|---|
| detect, scan, flag, audit, check, proofread, "is this AI", or judging individual quotations, even from different chapters | **Audit** (default) |
| fix, rewrite, repair, de-slop, humanize, "make it sound natural," "clean this up" | **Repair** |
| patterns across scenes or chapters, "across my novel" | **Cross-Chapter Audit** |

In Repair mode, diagnose first. If an audit of the same text already exists, repair from it and add anything new you find.

## Scope

Line-level reading works best on 1,500–2,500 words, roughly one scene. Above about 3,000 words, split at the scene breaks, audit each scene separately, then read the whole once for patterns between scenes. Report the results together. With no scene breaks, split at natural turns.

## Counting Script

When you can run code, and the text is a file or longer than about 1,000 words, don't count by eye. Save it as plain text, one file per chapter, and run this skill's script:

`python3 scripts/measure.py chapter1.txt chapter2.txt`

(The path is relative to this skill's folder.) Use its numbers for checks 5 and 6 and for the Cross-Chapter Audit.

- Its pattern matches are candidates, not findings. Read each in context and apply the False-Positive Guards. Never flag a line only because the script matched it.
- It misses most slop, so still read the whole text.
- It counts only double-quoted dialogue.
- Report the numbers that matter in plain words. Don't paste the raw report.

Without code execution, count by hand and call the counts approximate.

---

# PART 1 — DETECTION

## Read for substance before syntax

Checks 2–4 adapt Mai-Lan Khong's [draft review questions](https://www.mailankhong.com/what-is-ai-slop) to fiction. Run all six in every mode.

1. **Read in context.** Read the exchange before a reply and the action around a narrative line. For isolated quotations, judge only what is visible, mark context-dependent suspicions as uncertain, and never infer a chapter-wide habit from selected highlights.
2. **Test deletion.** Silently skip the line, then reread the join. What becomes harder to feel, picture or understand? Voice, comic timing, atmosphere, ambiguity and pleasure are real contributions. Inspect openings and final paragraphs separately. Check whether a hook pays off and whether a closer merely announces the significance of the previous beat. Allow deferred payoffs.
3. **Check the evidence.** Locate the detail supporting a claim about a character or the world. Check what the viewpoint character could know. Try the line in an unrelated scene with the names changed. Flag a portable moral or abstract pronouncement that replaces an observation or repeats what the scene already conveys. Distinguish intentional uncertainty or self-deception from unsupported narration.
4. **Test the rhythm.** For a contrast, state what changes between the halves. For a triad or staircase of fragments, identify what each part adds. Read dialogue aloud in the speaker's circumstances. Does the reply correct a real misunderstanding, evade a demand or pursue something the speaker wants? Flag symmetry that supplies a false distinction or turns different speakers into the same essayist.
5. **Check the larger pattern.** Look for scenes repeatedly arranged to deliver a quotable insight, a prop returning solely to complete a metaphor, or a gloss on every emotional beat. Compare functions, not just repeated words. A recurring object can change meaning or solve a practical problem. Require evidence before calling a callback forced. Count each repeated construction across all the pages supplied, not just within one scene, including its use by different speakers and narrators. Report the count as covering the supplied pages only.
6. **Measure sameness.** Count how each scene ends, the typical length of a speech, the share of speeches that are questions, and whether anyone ever talks at length. Compare neighbouring chapters when they are available. Even texture is a finding even when every line is clean.

**Calibration.** In "Did she forget?" / "She didn't forget. She refused." the correction changes responsibility. Leave it. After "He put her key back through the letterbox," a closing "Sometimes letting go is the bravest choice of all" imposes a generic verdict and erases ambiguity. Flag the closer even without a familiar syntax tell.

## Taxonomy

### 1. Formulaic & Symmetrical Syntax
- Contrastive pivots used to sound incisive (`not X, but Y`; `less X than Y`; negation then correction).
- Repeated sentence molds, balanced parallel clauses, forced triads, colon-revealed payoffs.
- Participial tails that explain emotion or simultaneity (`..., feeling the weight of it`).
- Uniform sentence length or evenly sculpted cadence across consecutive paragraphs.

### 2. Manufactured Voice & Over-Polishing
- Narration that tries to make every line clever, poetic or quotable.
- Punchlines, dramatic fragments or summary bows closing every paragraph or every scene.
- Inflated figurative language, or hedged emotional vagueness where a concrete observation belongs.
- Explaining the emotional meaning of a beat immediately after showing it.
- Announcing a reveal just before it happens, or proving the same discovery twice.
- Hiding something the viewpoint character plainly knows, only to tease the reader.
- Back-cover or premise-summary phrasing leaking into the narrative.
- Silences and pauses that narrate themselves (`the silence said...`, `he let the words hang`, `I let the silence stretch`), especially when they recur or tell the reader what the quiet meant.
- Fake depth: a comparison or contrast that sounds profound but has no clear meaning (`the silence said more than awe`). State what is compared with what; if you cannot, flag it.

### 3. Summary Drift & Lack of Friction
- Overview openers (`he learned`, `for a while`, `over the next few days`) compressing spans where a live scene belongs.
- Frictionless progression: no interruptions, misfires, half-finished thoughts or logistical drag.
- Timing that is too convenient, with nothing earlier to prepare it.
- Filter-word distancing (`he noticed`, `she felt`, `he realized`, `she watched`).

### 4. Voice Collapse & Stock Characterization
- Every character sharing the narrator's vocabulary and polished rhythm.
- Interview cadence: long runs of short question and short answer, or a feeder line (`Why not?`) that exists only to set up a good reply.
- A speaker summing up evidence the reader has just watched.
- Generic gestures as filler between lines: nodding, exhaling, looks that last too long, holding on to furniture.
- Default character names; dialogue floating in an empty room.

### 5. Repetition & Generic Diction
- Props, motifs, comparisons, callbacks, sentence openers or whole sentences recurring in a scene or across chapters.
- Clusters of worn AI-favored adjectives, abstract nouns, sensory clichés and stock body reactions.
- Punctuation crutches, or formatting residue from raw model output.

## Severity

- **High:** clear formulaic scaffolding, heavy repetition, voice collapse, summary replacing a key scene, dense cliché clustering, or a gloss that weakens one of the text's most important moments.
- **Medium:** isolated suspicious phrasing in an otherwise solid paragraph, mild filter-word stacking, slight rhythmic sameness.
- **Ignore:** single ordinary words, isolated idioms, one em dash or one metaphor by itself. Still test what the line contributes.

## False-Positive Guards — read before flagging

- **Cluster over isolation.** Flag when patterns cluster, recur mechanically, or read as assembled and not observed.
- **Voice is not slop.** A stylized narrator, dialect, deliberate fragments or an ornate speaker is a choice. Check whether it is consistent and doing work.
- **Genre convention is not slop.** Noir terseness, romance interiority, thriller chapter-end hooks, epic-fantasy formality.
- **Eloquence is not slop.** A strong image that suits the viewpoint character and earns its place stays.
- **No invented nitpicks.** If a section reads clean, say so and stop. Never pad a report, set a quota of flags, or upgrade a suspicion solely because the user challenges an earlier verdict.
- **Judge impact.** A single empty paragraph can undermine a scene. Clean: no material problem. Light: local excess. Moderate: recurring interference or a compromised key beat. Heavy: formula substituted for substance throughout.

## Audit Output Format

**Verdict:** `[Clean | Light | Moderate | Heavy]` — one sentence naming the one or two dominant habits, or confirming it reads clean.

**Flagged Lines:** grouped by scene when there is more than one scene, otherwise by category at 6+ flags.
- `"exact verbatim quote"` — [Category | High/Medium]: the concrete loss or redundancy in one line. Identify the nearby beat it repeats or the distinction it fails to make. A pattern label alone is insufficient. Preserve case and punctuation.

**Repetition & Cadence:** only items appearing twice or more, and only when they affect the reading. Give a count when the count is the evidence. Omit rates for short excerpts. Omit if there is nothing to report.

**Proofreading:** real errors only, kept apart from the slop flags and left out of the verdict. Omit if there is nothing.
- Follow each object through the scene: put down, picked up, open, folded, already hung up.
- Check dates, sums, places and who knows what.
- Check that every pronoun and speaker is clear when read aloud, and that nobody speaks twice running by accident.

**Scene Health:** for continuous scenes only, 2–3 lines max, on live scene versus summary, speaker distinctiveness and narrator restraint.

In Audit mode: no rewrites or substitute lines. Say plainly that the text has not been changed.

### Cross-Chapter Audit

Skip single-line nitpicks. Report only recurring motifs and imagery, repeated scene openers and closers, uniform paragraph endings, character voice bleed, tic words, structural sameness, repeated empty conclusions and mechanically resolved callbacks. Include the measurements from check 6, chapter by chapter. Explain what each repetition costs the reader. Cite chapter locations, not full quotes.

---

# PART 2 — REPAIR

Only in Repair mode. The goal is prose that sounds like *this writer on a good day*, not prose that sounds like a different, better writer.

## Voice Calibration — do this first

Select up to four unflagged sentences from the passage when available. They set the ceiling. Match them on:
- diction level (don't raise vocabulary, ever)
- sentence-length range and where the longest sentences fall
- punctuation habits the author actually uses
- POV distance, tense and narrator temperature

If everything is flagged and there is no clean sample, default to plain, concrete prose.

## Repair Hierarchy — try in this order

Before changing a flagged line, identify what must survive. When the wording is strained but the insight matters, preserve the insight. With insufficient context, leave doubtful lines intact.

1. **Cut.** Most slop is additive. Deleting the participial tail, the summarizing closer or the explanatory second half fixes it outright.
2. **Demote.** Turn the clever construction into a plain statement.
3. **Ground.** Replace an abstraction with a specific physical detail already available in the scene.
4. **Rewrite.** Last resort, one sentence at a time.

## Category-Specific Moves

- **Empty contrastive pivot** → keep one half, usually the second.
- **Participial tail** → cut it, or break into a second short sentence.
- **Tidy closer** → delete it. Check whether the paragraph lands harder without it.
- **Narrated silence or pause** → cut the gloss; keep the pause only if it changes what someone does.
- **Fake depth** → cut it, or state the plain meaning if the scene supports one.
- **Punchline scene endings** → let some scenes end on an action or in mid-movement, so the strongest ending stands out.
- **Explained emotion** → keep the gesture, cut the gloss.
- **Announced or doubled reveal** → keep the stronger proof, cut the other.
- **Convenient timing** → prepare it earlier in the scene with something ordinary.
- **Withheld knowledge** → say it plainly.
- **Filter words** → delete the filter, promote the object (`he noticed her hands shaking` → `her hands were shaking`).
- **Summary drift** → convert the strongest compressed beat into live scene. Leave genuine transitions as summary.
- **Voice collapse** → differentiate one speaker per pass using sentence length, vocabulary range and what they refuse to say. Don't give anyone a catchphrase.
- **Interview cadence** → let people volunteer things, answer a different question or say nothing. Fold a feeder line into the reply it sets up.
- **Generic gesture** → cut it, or swap in an action tied to what's physically in the room.
- **Cliché cluster** → cut the weakest two-thirds; keep one and make it specific.
- **Em-dash overuse** → change only where repeated interruptions distort the voice. No numerical target.

## Anti-Overcorrection Rules

- Don't replace one formula with another. Sentence lengths that vary on a schedule are still a pattern.
- Don't flatten everything to short declaratives. Monotone-terse is its own slop.
- Don't strip all em dashes, adverbs or figurative language. Reduce to natural density.
- **Don't strip the prose bare.** Repeated passes over the same text remove good images along with bad ones. If a text has already been repaired, flag less, and say so when it is becoming too plain.
- Don't raise the register. If the author writes plainly, keep the fix plain.
- Don't add plot facts, backstory, objects or character knowledge. If a repair cannot work without something new, keep it small and name it in the change log.
- Keep the passage within 10% of its original length unless converting summary to scene requires more; say so if it does. Count the words before delivering. If a repair runs more than 10% short, restore the author's material, starting with the weakest cuts, until it is within 10%, and list restored flags under "Left Alone." Never make up the length with new padding.
- Leave intentional stylistic choices alone and list them under "Left Alone."

## Check Your Own Repairs

Reread every join in context, then audit your replacements as if someone else wrote them. Common faults:
- a new nod, look or stock beat in place of the old one
- a word repeated from a nearby line
- one person speaking twice in a row after a line was cut
- a pronoun that has lost its owner
- a reaction left behind when its cause was removed
- a shift in meaning or timing, a lost implication, or a clash with another scene

Confirm that every flagged line has been dealt with and that nothing outside the requested section has changed.

## Repair Output Format

**Verdict:** `[Clean | Light | Moderate | Heavy]` — the state before repair, in one sentence on the dominant habits repaired.

**Revised Passage:** the full edited text, clean, with no markup or annotation. When it runs longer than about a page, or the text lives in a file, save it as a new version, never overwrite the original, and deliver the file instead of pasting it.

**Change Log:** one line per fix, most significant first. Cap at 12 lines; if there are more, log the 12 largest and state the count of minor changes.
- `"original"` → `"revision"` — [Category]: what the change does.
- Pure deletions: `cut: "original"` — [Category]: why.
- Label proofreading corrections `Proofreading` and leave them out of the verdict.

**Left Alone:** flagged items deliberately not changed, one line each with the reason. Omit if empty.

## Hard Exclusions (both modes)

No praise, encouragement, craft lectures, plot summary or closing recap, and no follow-up questions unless the user asks for them. Write findings in plain words that a reader who is not an editor can follow.