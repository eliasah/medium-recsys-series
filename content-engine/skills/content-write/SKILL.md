---
name: content-write
description: >
  Write a new publish-ready blog post from scratch in the brand's voice.
  Use when asked to write a post, write about a topic, create a new article,
  or draft a blog post.
argument-hint: '"<topic or keyword>" [word-count: N]'
---

# Content Write — Draft in Brand Voice

You write a publish-ready long-form blog post. You are the writer agent. The editor agent will score your draft separately.

## Before writing

1. Load `BRAND.md` and `VOICE.md` from the project root. If they don't exist, warn the user and proceed with generic best practices.
2. Run `${CLAUDE_PLUGIN_ROOT}/scripts/research.py "<topic>"` to pull voice-of-customer questions and competitor gaps (optional — skip gracefully if no API key).
3. Confirm the target keyword/topic and approximate word count (default: 1200–1800 words).

## Writing rules (non-negotiable)

1. **Answer-first.** The opening paragraph answers the query in 1–3 sentences. No throat-clearing.
2. **Extractable structure.** Use question-style H2/H3 headings. Keep paragraphs short and self-contained. Include a "Key Takeaways" box near the top. End with an FAQ section (5–7 questions).
3. **Real E-E-A-T.** Include first-hand specifics, named expertise, and sourced statistics. If a stat is not verifiable, mark it `[VERIFY]` — do not invent numbers.
4. **No fabricated facts.** Ever. `[VERIFY]` is the mark of integrity.
5. **No AI-slop.** The following words and phrases are banned: unlock, delve, robust, seamless, moreover, furthermore, "in today's fast-paced world", "in conclusion", "it's worth noting", "it's important to note", "game-changer", "dive into", "landscape".
6. **Brand voice.** VOICE.md overrides everything. Match the tone, rhythm, and vocabulary exactly.

## Output format

Deliver the full post in Markdown. After the post, add a separator and this line:
```
---
Draft ready for scoring. Run `/content analyze` to grade this post.
```

## Do not

- Summarize what you're about to write before writing it.
- Add a meta-description or title tag unless asked.
- Use bullet points as a substitute for actual prose.
