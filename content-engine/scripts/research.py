#!/usr/bin/env python3
"""
Voice-of-customer research: surface what people ask about a topic.
Uses SerpAPI if configured; falls back to generating question frameworks.

Usage: python research.py "<topic>"
Config: ~/.content-engine/.env  (SERPAPI_KEY=...)
"""

import sys
import os
import json

ENV_FILE = os.path.expanduser("~/.content-engine/.env")

QUESTION_PREFIXES = ["what", "how", "why", "when", "which", "can", "is", "are", "does", "should"]


def load_env():
    env = {}
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    env[k.strip()] = v.strip()
    return env


def fetch_serpapi(topic, api_key):
    try:
        import urllib.request
        import urllib.parse
        params = urllib.parse.urlencode({
            "q": topic,
            "api_key": api_key,
            "engine": "google",
            "num": 10,
        })
        url = f"https://serpapi.com/search?{params}"
        with urllib.request.urlopen(url, timeout=15) as r:
            data = json.loads(r.read())

        questions = []
        for item in data.get("related_questions", []):
            questions.append(item.get("question", ""))
        for item in data.get("related_searches", []):
            q = item.get("query", "")
            if any(q.lower().startswith(p) for p in QUESTION_PREFIXES):
                questions.append(q)
        return questions
    except Exception as e:
        print(f"[SerpAPI failed: {e}]", file=sys.stderr)
        return []


def generate_framework(topic):
    """Generate question frameworks without an API."""
    return [
        f"What is {topic}?",
        f"How does {topic} work?",
        f"Why does {topic} matter?",
        f"What are the benefits of {topic}?",
        f"What are the risks of {topic}?",
        f"How do I get started with {topic}?",
        f"What are common mistakes with {topic}?",
        f"How long does {topic} take?",
        f"Is {topic} worth it?",
        f"What do experts say about {topic}?",
    ]


def main():
    if len(sys.argv) < 2:
        print("Usage: research.py \"<topic>\"", file=sys.stderr)
        sys.exit(1)

    topic = sys.argv[1]
    env = load_env()
    api_key = env.get("SERPAPI_KEY") or os.environ.get("SERPAPI_KEY")

    questions = []
    source = "framework"

    if api_key:
        questions = fetch_serpapi(topic, api_key)
        if questions:
            source = "serpapi"

    if not questions:
        questions = generate_framework(topic)

    result = {
        "topic": topic,
        "source": source,
        "questions": questions,
        "note": "Add SERPAPI_KEY to ~/.content-engine/.env for real search data." if source == "framework" else None,
    }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
