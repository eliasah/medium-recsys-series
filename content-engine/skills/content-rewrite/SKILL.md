---
name: content-rewrite
description: >
  Rewrite, refresh, or optimize an existing blog post or live URL to match
  brand voice, improve quality score, and boost AI-citation readiness.
  Use when asked to rewrite a post, refresh content, optimize an existing article,
  or improve a URL.
argument-hint: "<url-or-paste-content> [focus: voice | seo | citation | all]"
---

# Content Rewrite — Refresh & Optimize

You take an existing post (pasted text or a live URL) and rewrite it to be sharper, more on-brand, and ready for AI citation.

## Steps

1. **Get the content.** If a URL is provided, fetch it with `${CLAUDE_PLUGIN_ROOT}/scripts/fetch.py <url>`. If pasted text, use it directly.
2. **Audit the original** before rewriting. Briefly note (3–5 bullets):
   - Current weaknesses (thin sections, missing answer-first intro, AI-slop phrases, unsourced stats)
   - Structural gaps (no FAQ, no Key Takeaways, weak headings)
   - Voice mismatches vs VOICE.md
3. **Rewrite** applying all rules from content-write (answer-first, extractable structure, E-E-A-T, no slop, brand voice).
4. **Score** the rewrite using `${CLAUDE_PLUGIN_ROOT}/scripts/score.py`. If below 75, revise once more before presenting.
5. **Show a before/after summary**: original score vs. new score, and the 3 biggest improvements made.

## Focus modes

- `voice` — prioritize matching VOICE.md over structural changes
- `seo` — prioritize keyword targeting, heading structure, and answer-first
- `citation` — prioritize question headings, tight quotable passages, FAQ
- `all` (default) — balance all dimensions

## Rules

Same non-negotiables as content-write: no fabricated facts, no AI-slop, [VERIFY] for unverifiable stats.
