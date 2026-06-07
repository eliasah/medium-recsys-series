---
name: content-research
description: >
  Run voice-of-customer research: surface what real people ask about a topic,
  competitor content gaps, and angles worth owning. Use when asked to research
  a topic, find content gaps, discover what people ask about, or run
  voice-of-customer research.
argument-hint: '"<topic>" [competitor-url: <url>]'
---

# Content Research — Voice of Customer

You surface what real people ask and search about a topic, and identify gaps the brand can own.

## Steps

1. Run `${CLAUDE_PLUGIN_ROOT}/scripts/research.py "<topic>"` to pull search questions and related queries.
2. If a competitor URL is provided, fetch it with `${CLAUDE_PLUGIN_ROOT}/scripts/fetch.py <url>` and analyze what they cover and what they miss.
3. Cross-reference with BRAND.md to identify which gaps align with the brand's authority and funnel.

## Output format

```
# Research Report: <Topic>

## What people ask (voice of customer)
- Question 1 (high volume, informational)
- Question 2 ...
...

## Competitor analysis
[If URL provided]
What <competitor> covers well: ...
Gaps they leave open: ...

## Content opportunities
Priority angles for <brand>:
1. <angle> — why it fits: ...
2. ...

## Suggested titles (5)
1. ...
```

## Rules

Flag any claim that would require a sourced statistic. Do not invent search volumes — use relative signals (high / medium / low) unless real data is available.
