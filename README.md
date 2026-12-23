# Claude Fiction Anti-Slop Editor

A Claude skill that finds AI slop in fiction and repairs it in the author's own voice.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Most "humanizer" prompts swap one formula for another or sand the prose flat. This one works like a blunt line editor. It tells you what reads synthetic and why, and it changes your text only when you ask.

**[Download the skill (ZIP)](https://github.com/novafields/Claude-Fiction-Anti-Slop-Editor-/raw/main/dist/ai-slop-audit-and-repair.zip)** · [Read the full skill](skills/ai-slop-audit-and-repair/SKILL.md)

## Example

This sample was written for the README to show the output format.

**Before**

> Mara washed the two cups in the sink and left the envelope on the counter, propped against the kettle. The tap ran cold until seven, so she did the job badly. Her brother's handwriting leaned the wrong way, same as it had on every school book he ever lost. She dried her hands on her jeans, sat down, and got a thumbnail under the flap.
>
> Inside was a gas bill with her name on it, eleven months overdue, for a house she had never lived in. She read it twice, feeling the weight of it.
>
> "You absolute sod," she told the kettle.
>
> Then she went to find her coat. Some debts are never about money.

**Audit**

> **Verdict:** Light. Two lines explain a beat the scene has already landed.
>
> **Flagged Lines:**
> - `"Some debts are never about money."` — [Manufactured Voice | High]: a portable moral that would fit any family story, placed after she has already acted.
> - `"feeling the weight of it"` — [Formulaic Syntax | Medium]: reading the bill twice already shows this.

**Repair**

> [...] She read it twice.
>
> "You absolute sod," she told the kettle.
>
> Then she went to find her coat.

Everything else stays as the author wrote it.

## Modes

| Mode | Ask for it with | What you get |
|---|---|---|
| **Audit** (default) | "audit", "check", "scan", "flag" | A verdict and quoted lines with reasons. No rewriting. |
| **Repair** | "fix", "rewrite", "repair", "de-slop" | The edited passage, a change log, and a list of what was left alone. |
| **Cross-Chapter Audit** | "patterns across chapters", "across my novel" | Repeated motifs, openers, closers and voice bleed, chapter by chapter. |

## What it looks for

- **Formulaic syntax:** "not X, but Y" pivots, forced triads, participial tails
- **Manufactured voice:** quotable closers, explained emotions, silences that narrate themselves
- **Summary drift:** key scenes compressed into overview, filter words, convenient timing
- **Voice collapse:** every character talking like the narrator, interview-style dialogue
- **Repetition:** recurring props, gestures, sentence openers and stock phrases

## What it leaves alone

- Dialect, fragments and ornate narrators that are doing work
- Genre conventions, such as noir terseness or thriller chapter hooks
- A single em dash, idiom or metaphor
- Clean prose, which it reports as clean

Repairs try cutting first and rewriting last. They aim to stay within 10% of the original length, keep the author's vocabulary level, and add no new plot facts.

## Install

### Claude app

1. [Download the ZIP](https://github.com/novafields/Claude-Fiction-Anti-Slop-Editor-/raw/main/dist/ai-slop-audit-and-repair.zip). Don't unzip it.
2. On the web or desktop, open [claude.ai/plugins](https://claude.ai/plugins).
3. Click **Add**, then **Upload plugin**, and choose the ZIP.

If the menu looks different, see Anthropic's guide to [using skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Claude Code

```bash
git clone https://github.com/novafields/Claude-Fiction-Anti-Slop-Editor-.git slop-editor
mkdir -p ~/.claude/skills
cp -r slop-editor/skills/ai-slop-audit-and-repair ~/.claude/skills/
```

## Use

The skill runs only when you name it, so it won't interfere with ordinary editing requests.

```text
/ai-slop-audit-and-repair audit this scene: [paste text]
/ai-slop-audit-and-repair repair this scene: [paste text]
/ai-slop-audit-and-repair find patterns across these chapters: [attach files]
```

It works best on one scene at a time, roughly 1,500 to 2,500 words.

## Limits

- **It is not an AI detector.** Human writers produce every one of these patterns. The skill reports that a line "reads synthetic" and never claims to know who wrote it.
- Its flags are editorial judgments, and results can vary between runs and models. You have the final say.
- It is built for fiction and creative prose, not technical or academic writing.

## Repository layout

```text
skills/ai-slop-audit-and-repair/           the skill (SKILL.md and icon)
dist/ai-slop-audit-and-repair.zip          the same skill, packaged for upload
```

## Feedback

Bad flags and missed slop are both worth reporting. [Open an issue](https://github.com/novafields/Claude-Fiction-Anti-Slop-Editor-/issues) with the passage, the mode you used, and what the skill got wrong.

## Credits

Three of the substance checks adapt [Mai-Lan Khong's draft review questions](https://www.mailankhong.com/what-is-ai-slop) to fiction.

## License

[MIT](LICENSE). This is an independent project and is not affiliated with or endorsed by Anthropic.
