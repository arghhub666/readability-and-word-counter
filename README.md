# Readability and Word Counter

[![CI](https://github.com/arghhub666/readability-and-word-counter/actions/workflows/ci.yml/badge.svg)](https://github.com/arghhub666/readability-and-word-counter/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Agensi](https://img.shields.io/badge/Agensi-free_skill-7c3aed)](https://agensi.io/skills/readability-and-word-counter)

Free AI-agent skill: count words, sentences, and paragraphs, estimate reading and speaking time, score readability with Flesch Reading Ease and Flesch-Kincaid Grade, and flag long sentences and repeated words with concrete edits.

Get the skill on Agensi: https://agensi.io/skills/readability-and-word-counter

## What it does

- Exact counts from a small Python 3 script, nothing to install
- Reading time at 200 words per minute, speaking time at 150
- Flesch Reading Ease and Flesch-Kincaid Grade Level
- Every sentence over 25 words flagged, with a suggested split point
- Content words repeated three or more times listed

## Honest limits

The scores are designed for English. Syllables are estimated from spelling. A good score measures sentence and word length, not whether the ideas are clear.

## Test run

An 89-word sample draft scored ease 74.2 and grade 6.1, with one 42-word sentence flagged. A hand check on a 7-word text matched the script exactly.

## What's inside

This repository contains the complete free skill package:

- `SKILL.md`
- `scripts/readability.py`
- `LICENSE` - MIT License
- `.github/workflows/ci.yml` - automated checks that run on every push

The same skill is also listed for free on Agensi: https://agensi.io/skills/readability-and-word-counter

## License

[MIT](LICENSE). Copyright (c) 2026 ARGH.
