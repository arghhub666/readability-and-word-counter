---
name: readability-and-word-counter
description: Count words, sentences, and paragraphs in English text, estimate reading and speaking time, score readability with Flesch Reading Ease and Flesch-Kincaid Grade, flag long sentences and repeated words, and give concrete edits. Use when a writer, student, blogger, or creator asks how long a draft is, how hard it is to read, or how to make it clearer.
---

# Readability and Word Counter

Measure a draft before you publish it. This skill counts the text with a
small Python script so the numbers are exact, then turns those numbers into
specific edits instead of vague advice like "make it simpler".

## When to use it

- A writer asks how many words a draft has, or whether it fits a limit.
- A blogger or student wants to know if a piece reads at the right level
  for its audience.
- A speaker wants to know how long a text takes to read aloud.
- A draft feels heavy and the writer wants the exact sentences that drag.

## What you need from the user

1. The text itself, pasted or as a file.
2. The audience, if they know it (children, general readers, specialists).
3. Any target: a word limit, a grade level, or a reading time.

If the audience is not stated, assume general adult readers and say so.

## How to run the count

Save the text to a file, then run the included script:

```bash
python3 scripts/readability.py draft.txt
python3 scripts/readability.py --json draft.txt
cat draft.txt | python3 scripts/readability.py -
```

The script needs Python 3 and nothing else. It reports words, characters,
sentences, paragraphs, average words per sentence, reading time at 200
words per minute, speaking time at 150 words per minute, Flesch Reading
Ease, Flesch-Kincaid Grade Level, every sentence over 25 words, and
content words repeated three or more times.

## How to read the scores

Flesch Reading Ease runs from about 0 to 100. Higher is easier.

| Score | Reading level |
| --- | --- |
| 90 to 100 | Very easy, average 11-year-old |
| 80 to 90 | Easy, conversational English |
| 70 to 80 | Fairly easy |
| 60 to 70 | Plain English, 13 to 15 year olds |
| 50 to 60 | Fairly difficult |
| 30 to 50 | Difficult, college graduates |
| 0 to 30 | Very difficult, academic or legal |

Flesch-Kincaid Grade is the US school grade needed to understand the text
on a first read. Grade 6 to 8 suits most general audiences. Grade 10 and
above suits specialists who expect technical language.

Both scores come from sentence length and syllables per word. They measure
surface difficulty, not whether the ideas are clear or correct.

## How to give edits

Work from the script output, in this order:

1. **Long sentences first.** For each sentence over 25 words, show where to
   split it. Split at "and", "but", "which", or a comma before a new
   subject. Keep the writer's wording where you can.
2. **Repeated words.** If a content word appears three or more times in a
   short piece, suggest a pronoun or a specific alternative for some of
   them. Do not swap in a fancy synonym that changes the meaning.
3. **Grade level.** If the grade is above the audience, the two levers are
   shorter sentences and shorter words. Name the longest words and offer
   plain replacements, for example "use" instead of "utilize", "help"
   instead of "facilitate", "about" instead of "approximately".
4. **Length.** If there is a word limit, say how many words to cut and
   point at the paragraph that can lose the most.

After edits, offer to run the count again so the writer sees the change.

## Example

Input: an 89-word draft about clear writing and a garden club.

Output from the script:

```
Words: 89
Sentences: 7
Paragraphs: 2
Average words per sentence: 12.7
Reading time at 200 wpm: 0.45 minutes
Speaking time at 150 wpm: 0.59 minutes
Flesch Reading Ease: 74.2 (fairly easy)
Flesch-Kincaid Grade: 6.1
Long sentences (over 25 words):
  #3 (42 words): Each sentence should carry one clear idea, ...
Repeated content words (3 or more times):
  garden: 3
```

Edits to give: sentence 3 carries two ideas, so split it after "topic".
The word "garden" appears three times in four sentences, so the third one
can become "it". The grade level already suits general readers, so no
vocabulary changes are needed.

## Honest limits

- The scores are designed for English. Other languages will produce
  numbers, but the numbers will not mean anything.
- Syllables are estimated from spelling, so unusual words, names, and
  abbreviations can be off by one syllable.
- Reading time assumes 200 words per minute and speaking time 150. Real
  readers and speakers vary, so treat both as estimates.
- A good score does not mean good writing. Short sentences can still be
  confusing, and some topics honestly need long words.
- The script counts what it is given. Headings, lists, and tables pasted
  as plain text are counted as words like everything else.

## Troubleshooting

- **"No words found in the input."** The file is empty or contains only
  punctuation. Check the file path and paste the text again.
- **Sentence count looks too low.** The splitter needs a capital letter
  after a full stop. Text written all in lowercase reads as fewer, longer
  sentences. Capitalize sentence starts or accept the estimate.
- **Score above 100 or grade below 0.** Very short, simple text does this.
  It means the text is as easy as the scale can express, not an error.
- **Abbreviations split sentences.** "Dr. Smith" can count as two
  sentences. For a draft full of titles, the sentence count runs high and
  the grade runs low. Note it in your answer.
