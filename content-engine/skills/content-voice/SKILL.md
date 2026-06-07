---
name: content-voice
description: >
  Capture a brand's voice from their website and save it as BRAND.md and VOICE.md.
  Use when asked to capture brand voice, initialize brand profile, set brand voice,
  or run "voice init".
argument-hint: "init <url>  — fetches the brand site and builds BRAND.md + VOICE.md"
---

# Content Voice — Brand Voice Capture

You capture a brand's voice from their live website and produce two durable files the rest of the content engine uses.

## Steps

1. **Fetch the brand's website** using Firecrawl (via `${CLAUDE_PLUGIN_ROOT}/scripts/fetch.py <url>`). Parse the raw markdown/HTML returned. If the URL returns an error, try common variants (e.g. `.co` vs `.com`, `www.` prefix) before giving up.

2. **Extract brand data** from the fetched copy:
   - What they sell and to whom
   - Core positioning and unique angle
   - Social proof (reviews, ratings, awards, testimonials)
   - What content should funnel toward (purchase, trial, email signup)
   - Any regulatory constraints (health claims, finance disclaimers)

3. **Extract voice signals**:
   - Tone (playful, authoritative, clinical, irreverent…)
   - Point of view (first person brand, second person reader…)
   - Sentence rhythm (short punchy vs. long flowing)
   - Signature phrases and vocabulary
   - Words and constructions they never use

4. **Ask 2–3 clarifying questions** if the site copy is sparse (e.g. a landing page with <200 words). Otherwise proceed.

5. **Write `BRAND.md`** in the project root with this structure:
```
# Brand: <Name>

## What they sell
...

## Target audience
...

## Positioning
...

## Proof assets
...

## Content funnel goal
...

## Regulatory notes
...
```

6. **Write `VOICE.md`** in the project root with this structure:
```
# Voice: <Name>

## Tone
...

## Point of view
...

## Sentence rhythm
...

## Signature phrases
...

## Never use
- word/phrase 1
- word/phrase 2
...

## Before / After examples
**Don't:** ...
**Do:** ...

**Don't:** ...
**Do:** ...
```

7. Confirm to the user: "Voice captured. BRAND.md and VOICE.md saved. Ready to write."

## Important
- Concrete before/after examples in VOICE.md move the model far more than adjectives. Include at least 3.
- The "Never use" blocklist must include standard AI-slop: unlock, delve, robust, seamless, moreover, furthermore, "in today's fast-paced world", "in conclusion".
- Add any brand-specific forbidden phrases you find in the copy analysis.
