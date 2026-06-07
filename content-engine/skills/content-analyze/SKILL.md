---
name: content-analyze
description: >
  Score and analyze a blog post draft for quality, AI-citation readiness,
  and brand voice. Use when asked to analyze, score, grade, quality-check,
  or get an AI-citation or geo report on a draft or URL.
argument-hint: "<paste content or file path> [mode: score | geo | full]"
---

# Content Analyze — Score & Quality Report

You run the deterministic scoring engine and produce a quality report. You are the editor agent — separate from the writer, so you grade honestly.

## Steps

1. Get the content (pasted text, file path, or URL fetched via `${CLAUDE_PLUGIN_ROOT}/scripts/fetch.py`).
2. Run `${CLAUDE_PLUGIN_ROOT}/scripts/score.py "<content_file>"` to get the numeric score and dimension breakdown.
3. Load VOICE.md and check brand voice alignment (manual review — the script checks structure, not voice).
4. Produce the quality report below.

## Score dimensions (0–100)

| Dimension | Weight | What it measures |
|-----------|--------|-----------------|
| Readability | 20% | Flesch reading ease + grade level |
| Structure | 25% | Answer-first intro, question headings, Key Takeaways, FAQ |
| Depth | 20% | Substance vs. thin filler, specific claims |
| AI-citation | 20% | Question-style headings, tight quotable passages, FAQ presence |
| Originality | 15% | AI-slop phrase count, repetitive openers, hedging language |

Passing threshold: **75/100**. Below 75, the draft needs another pass.

## Output format

```
# Content Quality Report

## Overall score: XX/100  [PASS / NEEDS REVISION]

### Readability: XX/20
...

### Structure: XX/25
...

### Depth: XX/20
...

### AI-citation readiness: XX/20
...

### Originality: XX/15
Slop phrases found: [list any flagged phrases]
...

## Brand voice alignment
[Honest assessment vs. VOICE.md]

## Top 3 improvements to make
1. ...
2. ...
3. ...

## What's working
...
```

## Geo / AI-citation mode

If `mode: geo` is specified, focus the report on AI-citation readiness:
- Are headings phrased as questions AI models would query?
- Are passages short and self-contained enough to quote directly?
- Is there a clear FAQ?
- Does the intro answer the query in 1–3 sentences?
- Are claims sourced or marked [VERIFY]?

Rate each on a 1–5 scale and give specific rewrite suggestions.

## Rules

- Do not soften the score to be encouraging. A 68 is a 68.
- The score is a signal, not a judgment. State what to fix, not what's bad about the writer.
- Never suggest inventing statistics to raise the Depth score.
