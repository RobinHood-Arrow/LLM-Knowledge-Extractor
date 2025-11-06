import re
import json
from collections import Counter
from typing import List, Dict, Any, Optional
import os
import openai

STOPWORDS = {
    "the",
    "and",
    "for",
    "with",
    "that",
    "this",
    "from",
    "are",
    "was",
    "were",
    "has",
    "have",
    "not",
    "but",
    "you",
    "your",
    "will",
    "its",
    "it's",
    "a",
    "an",
    "in",
    "on",
    "at",
    "by",
}


def _tokenize_words(text: str) -> List[str]:
    return re.findall(r"\b[\w'-]{2,}\b", text)


def _extract_top_nouns(text: str, top_n: int = 3) -> List[str]:
    """Naive noun extractor (heuristic):

    - tokenizes text
    - builds candidate noun set from: titlecase tokens, tokens appearing after determiners (a/an/the),
      and tokens with common noun suffixes
    - counts frequency and returns the top_n
    """
    tokens = _tokenize_words(text)
    if not tokens:
        return []

    lowered = [t.lower() for t in tokens]
    freq = Counter(lowered)

    candidates = set()
    common_noun_suffixes = ("ion", "ment", "ness", "ity", "ship", "age", "ity", "er", "ist", "ism")

    for orig, low in zip(tokens, lowered):
        if orig[0].isupper() and low not in STOPWORDS:
            candidates.add(low)

    for i in range(len(lowered) - 1):
        if lowered[i] in {"the", "a", "an"}:
            cand = lowered[i + 1]
            if cand not in STOPWORDS:
                candidates.add(cand)

    for t in lowered:
        if any(t.endswith(suf) for suf in common_noun_suffixes) and t not in STOPWORDS:
            candidates.add(t)

    if not candidates:
        candidates = {w for w in freq.keys() if w not in STOPWORDS}

    ranked = sorted(candidates, key=lambda w: (-freq[w], w))
    return ranked[:top_n]


def _call_openai(text: str) -> Dict[str, Any]:
    """Call OpenAI's ChatCompletion to get structured metadata (summary, title, topics, sentiment, confidence_score)."""

    client = openai.OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
    )

    response = client.responses.create(
        model="gpt-4o",
        instructions=(
            "You are a string for JSON generator. Given an input text, produce a JSON object with the following keys:"
            " summary (1-2 sentence summary), title (string or null), topics (array of up to 3 short topic strings),"
            " sentiment (one of positive/neutral/negative), confidence_score (float between 0 and 1). Return ONLY valid String so that can I parse it directly to make json."
        ),
        input=f"Text:\n\n{text}",
    )

    content = response.output_text
    content = content[content.find('{'): content.rfind('}') + 1]

    try:
        parsed = json.loads(content)
    except Exception:
        parsed = {}
    return parsed


def analyze_text(
    text: str
) -> Dict[str, Any]:
    """Analyze a block of unstructured text.

    Returns a dictionary with keys:
    - summary: 1-2 sentence summary (string)
    - title
    - topics
    - sentiments
    - keywords
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    parsed = _call_openai(text)

    summary = parsed.get("summary", "") or ""
    title = parsed.get("title", "") or ""
    topics = parsed.get("topics", []) or []
    sentiment = parsed.get("sentiment", "") or ""
    confidence_score = parsed.get("confidence_score", 0.0)

    keywords = _extract_top_nouns(text, top_n=3)

    return {
        "summary": summary,
        "title": title if title else "",
        "topics": topics,
        "sentiment": sentiment,
        "confidence_score": confidence_score,
        "keywords": keywords,
    }


__all__ = ["analyze_text"]
