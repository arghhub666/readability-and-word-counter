#!/usr/bin/env python3
"""Count words and score readability for English text.

Standard library only. Reads a text file or standard input and prints
counts, reading and speaking time, Flesch Reading Ease, Flesch-Kincaid
Grade Level, long sentences, and repeated content words.

Usage:
    python3 readability.py draft.txt
    python3 readability.py --json draft.txt
    cat draft.txt | python3 readability.py -
"""

import argparse
import json
import re
import sys
from collections import Counter

WORD_RE = re.compile(r"[A-Za-z]+(?:['-][A-Za-z]+)*|\d+(?:[.,]\d+)*")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[\"'(\[]?[A-Z0-9])")

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "of", "to", "in", "on",
    "at", "for", "with", "by", "from", "as", "is", "are", "was", "were",
    "be", "been", "it", "its", "this", "that", "these", "those", "you",
    "your", "we", "our", "they", "their", "he", "she", "his", "her",
    "not", "no", "do", "does", "did", "have", "has", "had", "will",
    "would", "can", "could", "should", "than", "then", "so", "such",
    "into", "over", "under", "about", "after", "before", "when", "while",
    "who", "what", "which", "how", "all", "any", "each", "more", "most",
    "other", "some", "only", "also", "just", "very", "one", "two",
}

LONG_SENTENCE_WORDS = 25
READING_WPM = 200
SPEAKING_WPM = 150


def count_syllables(word):
    """Estimate syllables in one English word with vowel groups."""
    word = word.lower().strip("'-")
    if not word:
        return 0
    if word.isdigit():
        return 1
    vowels = "aeiouy"
    groups = 0
    previous_was_vowel = False
    for letter in word:
        is_vowel = letter in vowels
        if is_vowel and not previous_was_vowel:
            groups += 1
        previous_was_vowel = is_vowel
    if word.endswith("e") and groups > 1 and not word.endswith(("le", "ee", "ye")):
        groups -= 1
    return max(groups, 1)


def split_sentences(text):
    flat = re.sub(r"\s+", " ", text).strip()
    if not flat:
        return []
    parts = SENTENCE_SPLIT_RE.split(flat)
    return [part.strip() for part in parts if WORD_RE.search(part)]


def analyze(text):
    words = WORD_RE.findall(text)
    sentences = split_sentences(text)
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if WORD_RE.search(p)]
    syllables = sum(count_syllables(word) for word in words)

    word_count = len(words)
    sentence_count = max(len(sentences), 1) if word_count else 0
    avg_sentence_length = word_count / sentence_count if sentence_count else 0
    avg_syllables = syllables / word_count if word_count else 0

    if word_count and sentence_count:
        flesch_ease = 206.835 - 1.015 * avg_sentence_length - 84.6 * avg_syllables
        fk_grade = 0.39 * avg_sentence_length + 11.8 * avg_syllables - 15.59
    else:
        flesch_ease = 0.0
        fk_grade = 0.0

    long_sentences = []
    for index, sentence in enumerate(sentences, start=1):
        count = len(WORD_RE.findall(sentence))
        if count > LONG_SENTENCE_WORDS:
            long_sentences.append(
                {"sentence": index, "words": count, "text": sentence}
            )

    lowered = [w.lower() for w in words if w.isalpha()]
    content_words = [w for w in lowered if w not in STOPWORDS and len(w) > 2]
    repeated = [
        {"word": word, "count": count}
        for word, count in Counter(content_words).most_common(10)
        if count >= 3
    ]

    return {
        "words": word_count,
        "characters": len(text),
        "characters_no_spaces": len(re.sub(r"\s", "", text)),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "syllables": syllables,
        "avg_words_per_sentence": round(avg_sentence_length, 1),
        "avg_syllables_per_word": round(avg_syllables, 2),
        "reading_time_minutes": round(word_count / READING_WPM, 2),
        "speaking_time_minutes": round(word_count / SPEAKING_WPM, 2),
        "flesch_reading_ease": round(flesch_ease, 1),
        "flesch_kincaid_grade": round(fk_grade, 1),
        "long_sentences": long_sentences,
        "repeated_words": repeated,
    }


def ease_label(score):
    if score >= 90:
        return "very easy, understood by an average 11-year-old"
    if score >= 80:
        return "easy, conversational English"
    if score >= 70:
        return "fairly easy"
    if score >= 60:
        return "plain English, understood by 13 to 15 year olds"
    if score >= 50:
        return "fairly difficult"
    if score >= 30:
        return "difficult, best understood by college graduates"
    return "very difficult, academic or legal level"


def print_report(result):
    print(f"Words: {result['words']}")
    print(f"Characters: {result['characters']} ({result['characters_no_spaces']} without spaces)")
    print(f"Sentences: {result['sentences']}")
    print(f"Paragraphs: {result['paragraphs']}")
    print(f"Average words per sentence: {result['avg_words_per_sentence']}")
    print(f"Reading time at {READING_WPM} wpm: {result['reading_time_minutes']} minutes")
    print(f"Speaking time at {SPEAKING_WPM} wpm: {result['speaking_time_minutes']} minutes")
    print(f"Flesch Reading Ease: {result['flesch_reading_ease']} ({ease_label(result['flesch_reading_ease'])})")
    print(f"Flesch-Kincaid Grade: {result['flesch_kincaid_grade']}")
    if result["long_sentences"]:
        print(f"\nLong sentences (over {LONG_SENTENCE_WORDS} words):")
        for item in result["long_sentences"]:
            print(f"  #{item['sentence']} ({item['words']} words): {item['text']}")
    else:
        print("\nNo sentence over 25 words.")
    if result["repeated_words"]:
        print("\nRepeated content words (3 or more times):")
        for item in result["repeated_words"]:
            print(f"  {item['word']}: {item['count']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="text file, or - for stdin")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a report")
    args = parser.parse_args()

    if args.file == "-":
        text = sys.stdin.read()
    else:
        try:
            with open(args.file, encoding="utf-8") as handle:
                text = handle.read()
        except OSError as error:
            print(f"Cannot read {args.file}: {error.strerror}", file=sys.stderr)
            return 1

    if not WORD_RE.search(text):
        print("No words found in the input.", file=sys.stderr)
        return 1

    result = analyze(text)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_report(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
