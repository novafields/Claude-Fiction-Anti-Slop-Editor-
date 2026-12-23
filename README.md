# Claude Fiction Anti-Slop Editor

A Claude skill that finds AI slop in fiction and repairs it in the author's own voice.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Most "humanizer" prompts swap one formula for another or sand the prose flat. This one works like a blunt line editor. It tells you what reads synthetic and why, and it changes your text only when you ask.

**[Download the skill (ZIP)](https://github.com/novafields/Claude-Fiction-Anti-Slop-Editor-/raw/main/dist/ai-slop-audit-and-repair.zip)** · [Read the full skill](skills/ai-slop-audit-and-repair/SKILL.md)

## Example

An original scene, written for this README to show the output format.

**Before**

> "You blinded my ship for forty minutes," Captain Dray said. "With civilians docked alongside."
>
> "With a tug standing by."
>
> "You didn't tell us about the tug."
>
> I let the silence settle over the room. Then I stood. "The enemy won't tell you either. They won't give you warnings. They won't give you tugs. Out there, comfort is a luxury, and luxury gets people killed."
>
> Dray opened his mouth, then shut it. His silence said more than any argument could.
>
> Captain Ibarra hadn't sat down since she came in. "My helmsman flew us in by eye. He's twenty. He threw up in his cap afterwards."
>
> "Did he hit anything?"
>
> "No."
>
> "Then today he learned what he's made of."
>
> "He learned what's in his cap."
>
> Someone laughed and turned it into a cough. I brought up the docking record for the third ship, the one with the long scrape down its port side, and left it on the wall.
>
> Nobody asked whose it was. Captain Mwale was already reading the floor.
>
> "Again on Friday," I said. "This time the tug stays home."

**Audit**

> **Verdict:** Moderate. Speech-making and narrated silences crowd a good argument.
>
> **Flagged Lines:**
> - `"Out there, comfort is a luxury, and luxury gets people killed."` — [Manufactured Voice | High]: a slogan that fits any war story.
> - `"His silence said more than any argument could."` — [Manufactured Voice | High]: never says what it said. Shutting his mouth is enough.
> - `"They won't give you warnings. They won't give you tugs."` — [Formulaic Syntax | Medium]: repeats the line before it for rhythm.
> - `"I let the silence settle over the room."` — [Manufactured Voice | Medium]: announces a pause that changes nothing.

**Repair**

> - `"They won't give you warnings. They won't give you tugs. Out there, comfort is a luxury, and luxury gets people killed."` → `"Nobody out there is going to keep a tug standing by for you."`
> - cut: `"His silence said more than any argument could."`
> - `"I let the silence settle over the room. Then I stood."` → `"I stood up and waited until Dray looked at me."`
>
> **Left Alone:** `"Then today he learned what he's made of."` It's pompous, and Ibarra's answer punctures it.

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

## Counting script

Language models are unreliable counters, so the skill includes [`measure.py`](skills/ai-slop-audit-and-repair/scripts/measure.py). It reports sentence and speech lengths, scene endings, repeated phrases and lines worth a second look. Claude runs it when it can execute code. You can also run it yourself (Python 3, nothing to install):

```bash
python3 skills/ai-slop-audit-and-repair/scripts/measure.py chapter1.txt chapter2.txt
```

It only finds candidates. It does not judge them, and it does not detect AI.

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
skills/ai-slop-audit-and-repair/           the skill (instructions, script, icon)
dist/ai-slop-audit-and-repair.zip          the same skill, packaged for upload
```

## Feedback

Bad flags and missed slop are both worth reporting. [Open an issue](https://github.com/novafields/Claude-Fiction-Anti-Slop-Editor-/issues) with the passage, the mode you used, and what the skill got wrong.

## Credits

Three of the substance checks adapt [Mai-Lan Khong's draft review questions](https://www.mailankhong.com/what-is-ai-slop) to fiction.

## License

[MIT](LICENSE). This is an independent project and is not affiliated with or endorsed by Anthropic.
