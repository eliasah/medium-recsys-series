#!/usr/bin/env python3
"""
Content quality scorer. Grades a post 0-100 across five dimensions.
Usage: python score.py <content_file_or_stdin>
"""

import sys
import re
import json
import math

try:
    import textstat
    HAS_TEXTSTAT = True
except ImportError:
    HAS_TEXTSTAT = False

SLOP_PHRASES = [
    "unlock", "delve", "robust", "seamless", "moreover", "furthermore",
    "in today's fast-paced world", "in conclusion", "it's worth noting",
    "it's important to note", "game-changer", "dive into", "landscape",
    "at the end of the day", "move the needle", "cutting-edge",
    "state-of-the-art", "leverage", "synergy", "paradigm", "holistic",
    "empower", "transformative", "revolutionary", "groundbreaking",
]

HEDGES = ["might", "could", "perhaps", "possibly", "may", "seems to", "appears to"]

QUESTION_HEADING_RE = re.compile(r"^#{1,3}\s+.+\?", re.MULTILINE)
H2_HEADING_RE = re.compile(r"^#{1,3}\s+", re.MULTILINE)
FAQ_RE = re.compile(r"(faq|frequently asked|common question)", re.IGNORECASE)
TAKEAWAYS_RE = re.compile(r"key takeaway", re.IGNORECASE)
VERIFY_RE = re.compile(r"\[VERIFY\]")
WORD_RE = re.compile(r"\b\w+\b")


def load_content(path_or_stdin):
    if path_or_stdin == "-" or not path_or_stdin:
        return sys.stdin.read()
    try:
        with open(path_or_stdin) as f:
            return f.read()
    except FileNotFoundError:
        print(f"File not found: {path_or_stdin}", file=sys.stderr)
        sys.exit(1)


def score_readability(text):
    """0-20 points. Uses textstat if available, otherwise heuristics."""
    if not HAS_TEXTSTAT:
        # Heuristic: average sentence length
        sentences = re.split(r"[.!?]+", text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        if not sentences:
            return 10
        avg_len = sum(len(WORD_RE.findall(s)) for s in sentences) / len(sentences)
        # Sweet spot: 12-20 words per sentence
        if 12 <= avg_len <= 20:
            return 18
        elif 8 <= avg_len <= 25:
            return 14
        return 10

    ease = textstat.flesch_reading_ease(text)
    grade = textstat.flesch_kincaid_grade(text)

    # Target: ease 50-70, grade 8-12
    ease_score = max(0, min(10, (ease - 30) / 4))
    grade_score = max(0, min(10, 10 - abs(grade - 10)))
    return round(ease_score + grade_score)


def score_structure(text):
    """0-25 points."""
    score = 0

    # Answer-first intro: first paragraph should be substantive (<= 100 words, > 20)
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    first_para_words = len(WORD_RE.findall(paragraphs[0])) if paragraphs else 0
    if 20 <= first_para_words <= 120:
        score += 6

    # Question-style headings
    q_headings = len(QUESTION_HEADING_RE.findall(text))
    score += min(7, q_headings * 2)

    # Key Takeaways section
    if TAKEAWAYS_RE.search(text):
        score += 6

    # FAQ section
    if FAQ_RE.search(text):
        score += 6

    return min(25, score)


def score_depth(text):
    """0-20 points."""
    words = WORD_RE.findall(text)
    word_count = len(words)

    # Word count baseline
    if word_count >= 1500:
        wc_score = 8
    elif word_count >= 1000:
        wc_score = 6
    elif word_count >= 600:
        wc_score = 4
    else:
        wc_score = 2

    # Specificity signals: numbers, named entities (rough heuristic)
    number_count = len(re.findall(r"\b\d+[\.,]?\d*\b", text))
    specificity_score = min(8, number_count)

    # Verify tags (shows honesty, small bonus)
    verify_count = len(VERIFY_RE.findall(text))
    verify_score = min(4, verify_count)

    return min(20, wc_score + specificity_score + verify_score)


def score_ai_citation(text):
    """0-20 points."""
    score = 0

    # Question headings
    q_headings = len(QUESTION_HEADING_RE.findall(text))
    score += min(8, q_headings * 2)

    # Short paragraphs (quotable)
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip() and not p.strip().startswith("#")]
    short_paras = sum(1 for p in paragraphs if 20 <= len(WORD_RE.findall(p)) <= 80)
    score += min(6, short_paras)

    # FAQ
    if FAQ_RE.search(text):
        score += 6

    return min(20, score)


def score_originality(text):
    """0-15 points."""
    text_lower = text.lower()
    score = 15

    # Penalize slop phrases
    slop_found = []
    for phrase in SLOP_PHRASES:
        count = text_lower.count(phrase.lower())
        if count > 0:
            slop_found.append((phrase, count))
            score -= min(3, count * 1.5)

    # Penalize excessive hedging
    hedge_count = sum(text_lower.count(h.lower()) for h in HEDGES)
    score -= min(3, hedge_count * 0.5)

    return max(0, round(score)), slop_found


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "-"
    text = load_content(path)

    r_score = score_readability(text)
    s_score = score_structure(text)
    d_score = score_depth(text)
    c_score = score_ai_citation(text)
    o_score, slop_found = score_originality(text)

    total = r_score + s_score + d_score + c_score + o_score
    passing = total >= 75

    result = {
        "total": total,
        "pass": passing,
        "dimensions": {
            "readability": {"score": r_score, "max": 20},
            "structure": {"score": s_score, "max": 25},
            "depth": {"score": d_score, "max": 20},
            "ai_citation": {"score": c_score, "max": 20},
            "originality": {"score": o_score, "max": 15},
        },
        "slop_found": [{"phrase": p, "count": c} for p, c in slop_found],
        "word_count": len(WORD_RE.findall(text)),
        "textstat_available": HAS_TEXTSTAT,
    }

    print(json.dumps(result, indent=2))

    if not passing:
        sys.exit(1)


if __name__ == "__main__":
    main()
