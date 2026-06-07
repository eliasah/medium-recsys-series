---
name: content-strategy
description: >
  Build a hub-and-spoke content strategy with topic clusters for a brand.
  Use when asked for content strategy, topic clusters, content calendar,
  pillar pages, hub and spoke content plan, or editorial strategy.
argument-hint: "[niche or product category] [num-clusters: N]"
---

# Content Strategy — Topic Clusters

You build a hub-and-spoke content strategy grounded in search intent and brand positioning.

## Steps

1. Load `BRAND.md` to understand what the brand sells, who they sell to, and what content should funnel toward.
2. Run `${CLAUDE_PLUGIN_ROOT}/scripts/research.py "<brand niche>"` to surface what people actually search and ask (skip gracefully if no API key).
3. Identify **3–5 hub topics** (pillar pages): broad, high-intent topics that the brand has authority to own.
4. For each hub, generate **5–8 spoke topics** (supporting posts): specific long-tail angles, question-based, that feed back to the hub.
5. Map each spoke to a search intent type: informational, navigational, commercial, transactional.

## Output format

```
# Content Strategy: <Brand>

## Hub 1: <Topic>
Pillar page angle: ...
Target keyword: ...
Spokes:
  1. <spoke title> — intent: informational — keyword: ...
  2. ...

## Hub 2: <Topic>
...

## Content funnel mapping
[Table showing hub → spoke → CTA alignment with BRAND.md funnel goal]

## Quick wins (publish first)
Top 3 posts to publish immediately, with rationale.
```

## Rules

Every spoke should pass the "would a real person search for this?" test. No manufactured topics to pad the list.
