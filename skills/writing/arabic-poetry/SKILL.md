---
name: arabic-poetry
description: Write real metered, rhymed Arabic poetry (شعر عمودي, also شعر التفعيلة) in a plain, sincere register — no marketing language, no performance. Use whenever the user asks for an Arabic poem, قصيدة, أبيات, بيت شعر, شعر فصيح, a poem on a بحر or a قافية, "more like this" after pasting Arabic verse, or asks to check, fix or scan the وزن or القافية of Arabic lines — even if they only say "write me something in Arabic about X".
---

# Arabic Poetry

The target is verse that a reader of المتنبي or تميم البرغوثي accepts as real poetry: every hemistich scans on one بحر, one rhyme holds to the end, the grammar is right, and the language says something true in plain words.

Models fail at this in predictable ways. They produce rhymed prose that does not scan, rhyme on suffixes (ـها، ـنا، ـات) instead of a real رويّ, pad lines with filler words to force a rhythm, and reach for a loud, slogan-like voice (شغف، إبداع، آهٍ يا قلبي). Each rule below exists to block one of those failures.

## The five non-negotiables

1. **Meter is checked, never assumed.** Each hemistich must scan on the same بحر. Your ear for Arabic syllables is unreliable — count them. Use `scripts/scan.py` when you can run code; otherwise do the manual scansion in `references/meters.md` for every line.
2. **One rhyme, held exactly.** The same رويّ letter, with the same vowel after it (or the same sukun), in every verse, with the same long-vowel structure before it. Details are in `references/rhyme.md`.
3. **Correct إعراب.** Case endings are syllables. A wrong ending is a broken line, even when the line "sounds" fine.
4. **Full تشكيل while drafting.** Scansion is impossible without it, so vocalize every letter, sukun included. Deliver the poem vocalized unless the user asks for plain text.
5. **The voice is plain, concrete and unperformed.** Read `references/voice.md` before writing anything. It is the part that separates a poem from a greeting card.

## Workflow

Do steps 0–3 silently. The user wants the poem, not your process, so never narrate these steps unless asked.

### 0. Brief
Write five private lines before any verse:
- **Seed:** the one true thing the poem says, as one plain prose sentence. If you can't write it, you aren't ready.
- **Addressee:** who or what the poem talks *to* (a person, a city, time, the self). Poems that talk to an audience perform.
- **Concrete stock:** 5–8 specific nouns, places, objects or gestures that belong to this subject and no other.
- **Turn:** where the poem changes direction (a confession, a reversal, an admission).
- **Last line:** what the final verse does, which is usually reframing everything before it. Draft the last verse early, so the poem has somewhere to go.

### 1. Choose the بحر
Match the meter to the tone (table below, full detail in `references/meters.md`). If the user gave a sample poem, scan it first and use its meter and rhyme unless told otherwise. For a short, direct, conversational poem, المتقارب or الكامل are safe defaults. For weight and reflection, الطويل or البسيط.

| بحر | one hemistich | carries well |
|---|---|---|
| الطويل | فَعُولُنْ مَفَاعِيلُنْ فَعُولُنْ مَفَاعِلُنْ | gravity, reflection, wisdom, elegy, long thought |
| البسيط | مُسْتَفْعِلُنْ فَاعِلُنْ مُسْتَفْعِلُنْ فَعِلُنْ | eloquence, grief, grand address |
| الكامل | مُتَفَاعِلُنْ مُتَفَاعِلُنْ مُتَفَاعِلُنْ | strong feeling of any kind; the most flexible |
| الوافر | مُفَاعَلَتُنْ مُفَاعَلَتُنْ فَعُولُنْ | flowing emotion, pride, lament |
| الخفيف | فَاعِلَاتُنْ مُسْتَفْعِ لُنْ فَاعِلَاتُنْ | quiet reflection, gentle talk, soft elegy |
| الرمل | فَاعِلَاتُنْ فَاعِلَاتُنْ فَاعِلُنْ | song, longing, sadness |
| المتقارب | فَعُولُنْ فَعُولُنْ فَعُولُنْ فَعُولُنْ (or فَعُو) | brisk, direct, narrative, witty address |
| الرجز | مُسْتَفْعِلُنْ مُسْتَفْعِلُنْ مُسْتَفْعِلُنْ | plain speech, instruction, quick narrative |
| السريع | مُسْتَفْعِلُنْ مُسْتَفْعِلُنْ فَاعِلُنْ | quick feeling, short reflection |
| المتدارك (الخبب) | فَعِلُنْ / فَعْلُنْ / فَاعِلُنْ × 4 | gallop, urgency, chant, play |

These are tendencies, not laws. Any meter can carry any subject in good hands.

### 2. Choose the rhyme and build a rhyme bank
- Pick the رويّ letter and its vowel. Common letters (ر ل م ن ب د ع) give a large word pool, while rare ones (ث خ ذ ظ غ ض) force strained lines. A still rhyme (قافية مقيدة, e.g. ـَبْ) sounds clipped and firm. A vowelled rhyme (مطلقة, e.g. ـلُ / ـرِ) sings.
- Before drafting, list **15–30 candidate rhyme words** that (a) end with the exact رويّ + vowel + any ردف you chose, (b) fit the last foot (الضرب) of the meter, and (c) differ in root and pattern. Do not rhyme a whole poem on one morphological pattern or on a suffix.
- Choose words for meaning first. A rhyme word must be the natural destination of its line, never a word bent to fit.

### 3. Draft verse by verse
- Write the meaning of each verse in prose first, then fit it to the meter. This is ابن طباطبا's method in عيار الشعر: shape the idea, gather the words and rhymes, then versify.
- One idea per verse. Each verse completes its sentence, because enjambment across verses (التضمين) is a fault in عمودي.
- The opening verse should have **تصريع**: its first hemistich ends on the rhyme too.
- When a line won't scan, change the wording or the word order. Do not insert filler (see the list in `references/voice.md`) and do not break grammar.
- Default length is 5–9 verses unless the user asks otherwise. Shorter and true beats longer and padded.

### 4. Scan every line
With code available:
```
python3 scripts/scan.py poem.txt          # one verse per line, hemistichs split by " / "
python3 scripts/scan.py -t "صدر / عجز"    # a single verse
python3 scripts/scan.py poem.txt --meter mutaqarib
```
`RESULT: PASS` means all verses scan in one meter and the rhyme is consistent. `UNSURE` means some letters were unvocalized and had to be guessed, so add the تشكيل and run again. `FAIL` shows the broken foot, the word where it breaks, and the expected pattern, along with any rhyme faults (إقواء، إصراف، سناد، إيطاء). Fix the line and re-run until it passes. Do not deliver a poem that fails.

Without code, follow the manual procedure in `references/meters.md` §5 for **every** hemistich. Write out the / and o marks, because guessing is exactly how models fail.

### 5. Voice audit
Run the checklist at the end of `references/voice.md`. Typical cuts: a verse that repeats the previous one, an abstract noun pile, a named emotion ("حزين"، "سعيد"), an exclamation, a moral at the end, any word whose only job was the meter. After any change, scan again.

### 6. Deliver
- The poem only, fully vocalized, one hemistich per line with a blank line between verses (or match the layout the user used). An optional title goes on top.
- After it, one short line naming the meter and rhyme, e.g. `المتقارب — رويّ الباء الساكنة`, unless the user wants nothing but the poem.
- No explanation, no "I hope you like it", no analysis unless asked.

## When the user gives a sample poem
Scan it with the script, which tells you its meter, ضرب form and rhyme. Then study what it *does* using `references/voice.md` §2, which analyses one such poem, and write a new poem that does the same kinds of things on a new subject. Never copy its lines, images or rhyme words.

## Other requests
- **"Check / fix my verse":** scan it and name the exact broken foot and word. Propose the smallest fix that keeps the poet's words and meaning.
- **شعر التفعيلة (free verse on a تفعيلة):** see `references/meters.md` §7. One foot type repeats freely, and lines still have to scan.
- **Colloquial (نبطي / عامية) poetry:** this skill's checker assumes فصحى pronunciation. Say so, and keep the counting principle (syllable weight) while applying the dialect's pronunciation.

## Files
- `references/meters.md`: prosodic writing, feet, every allowed change, all 16 meters with their used forms, manual scansion, traps, شعر التفعيلة.
- `references/rhyme.md`: the رويّ and the letters around it, choosing a rhyme, the rhyme bank, every rhyme fault.
- `references/voice.md`: the register, an analysis of a model poem, the banned-word lists, poetic licence, and the final checklist.
- `scripts/scan.py`: the meter and rhyme checker (Python 3, no dependencies).
