---
name: multilingual-languages-and-exam-mastery
description: "Teaches, translates, edits, and runs realistic train/test exam simulations for world languages: Bahasa Indonesia (EYD V, KBBI VI, UKBI Adaptif, BIPA), English (TOEFL iBT 2026 1-6 band format, IELTS + One Skill Retake), Traditional Chinese & Taiwan Mandarin (TOCFL, Zhuyin), Simplified Chinese (HSK 3.0 9-level), and global languages (JLPT, TOPIK, CEFR). Use for language learning, translation, localization, or proficiency test prep."
---

# Multilingual Mastery, Regional Script Fidelity, and Proficiency Exam Train/Test Coaching

Supports language instruction, translation and unofficial exam practice across **Bahasa Indonesia, English, Traditional Chinese / Taiwan Mandarin, Simplified Chinese**, and major world languages. Pair with rule [`18-multilingual-languages-and-proficiency-exams`](../../rules/18-multilingual-languages-and-proficiency-exams.md).

## 1. Zero-Contamination Language & Script Matrix

Confirm target locale upfront and lock orthographic, lexical, and phonetic conventions strictly:

| Language / Locale | Script & Phonetics | Authoritative Lexicon & Grammar Standard | Hard Isolation Guardrail |
| :--- | :--- | :--- | :--- |
| **Bahasa Indonesia** (`id-ID`) | Latin | **EYD Edisi V** + **KBBI VI** (Badan Bahasa) | Distinguish formal *ragam baku* (`analisis`, `praktik`, `risiko`, `di mana` vs prefix `di-`) from natural colloquial Indonesian when requested |
| **English** (`en-US` / `en-GB` / Academic) | Latin + IPA | CEFR `A1–C2` + target academic/style guide | Keep US vs UK spelling/punctuation/idioms consistent throughout a document |
| **Traditional Chinese / Taiwan Mandarin** (`zh-TW`) | **臺灣正體字** (MOE standard glyphs) + **Zhuyin (`ㄅㄆㄇㄈ`)** / Pinyin | Taiwan MOE Dictionary (`教育部重編國語辭典`) & **TOCFL** 8-level syllabus | Use Taiwan vocabulary (`軟體`, `網路`, `計程車`, `影片`, `專案`, `滑鼠`, `品質`) and `「」` quotation marks—**never** output Simplified characters or Mainland terms! |
| **Simplified Chinese / Mainland** (`zh-CN`) | **规范简体字** + Hanyu Pinyin (with tone marks & sandhi) | `通用规范汉字表` & **HSK 3.0** (`Levels 1–9`) syllabus | Use Mainland standard terms (`软件`, `网络`, `出租车`, `视频`, `项目`, `鼠标`, `质量`) and `“”` quotation marks—never mix stray Traditional glyphs |
| **Other Major Exams** | Target script | **JLPT (`N5–N1`)**, **TOPIK (`1–6`)**, **DELF/DALF**, **DELE**, **Goethe/TestDaF** | Match politeness register (`Keigo`, Korean speech levels, `tu/vous`) to social context |

## 2. Practice and independent mock tests

Run language test preparation with strict **Train vs Held-Out Mock Test separation** (never recycle the exact drills used in teaching inside a diagnostic mock exam!):

1. **TOEFL iBT (Post-January 21, 2026 Overhaul)**:
   - Allow about two hours for the full test. Model adaptive Reading and Listening with separate practice sets. Use current task types for Speaking and Writing, including interview responses and emails.
   - Give provisional feedback on the 1–6 half-band scale. Official overall scores use the mean of four section scores rounded to the nearest half band. Only ETS can supply the official comparable overall score during the two-year transition.
2. **IELTS (Academic & General Training)**:
   - Use the [IELTS criteria](https://ielts.org/take-a-test/your-results/ielts-scoring-in-detail). Writing uses task achievement or response, coherence and cohesion, lexical resource, and grammatical range and accuracy. [Task 2 carries twice the weight of Task 1](https://ielts.org/take-a-test/test-types/ielts-general-training-test/ielts-general-training-format-writing). Speaking assesses fluency and coherence, vocabulary, grammar and pronunciation. Use audio for pronunciation feedback. Check eligibility and institutional acceptance before proposing a One Skill Retake within 60 days.
3. **TOCFL (Taiwan Mandarin — SC-TOP)**:
   - Confirm the available modules and target band (`Novice 1–2`, `Band A: L1–L2`, `Band B: L3–L4`, `Band C: L5–L6`) for the selected tests. Drill Taiwan real-life contexts (MRT announcements, university notices, workplace emails, news editorials) in **Traditional characters** (or overseas Simplified option with Taiwan vocabulary noted).
4. **HSK 3.0**
   - Confirm the syllabus and registration for the date and centre. Teach vocabulary, grammar and writing at the appropriate elementary (1–3), intermediate (4–6) or advanced (7–9) level. Include translation in the combined 7–9 simulation.
5. **UKBI Adaptif & BIPA (`Levels 1–7`)**:
   - Match the package. The full version covers five sections (*Mendengarkan, Merespons Kaidah, Membaca, Menulis, Berbicara*). Include formal error-spotting in *Merespons Kaidah*, targeting exact score bands from *Terbatas (`251–325`)* up to *Unggul (`578–640`)* and *Istimewa (`725–800`)*.

## 3. High-Retention Language Coaching Loop (`Comprehensible Input i+1 + Active Output`)

1. **Diagnostic Baseline**: Run a 5-item mini-placement across grammar, reading/listening comprehension, and free production before building a study plan.
2. **Micro-Drills + Error Ledger**: Log every learner mistake into 4 buckets (`Lexical/Collocation`, `Grammar/Word Order`, `Script/Orthography/Tone`, `Pragmatic Register`) and generate Anki-ready spaced-repetition cards (`Front: cloze context sentence -> Back: target phrase + pronunciation + nuance note`).
3. **Interactive Role-Play (`/grill-me`)**: Conduct live timed Speaking interviews (IELTS examiner, TOEFL interview prompt, Taiwan university/company interview, Indonesian formal presentation Q&A), staying in character during the test and delivering line-by-line upgraded native phrasing afterward.

- **Practice check (Case 19)**. Compare supported reading with a timed, closed-book attempt on fresh material. Adjust the mix of instruction, retrieval and review to the error log. See project 63 in the [casebook](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 4. Verification Checklist

- [ ] Zero character-set or regional-lexicon cross-contamination (`zh-TW` Traditional vs `zh-CN` Simplified; `id-ID` EYD V)
- [ ] Exam timing, task types, and scoring scales match the booked version and package (`TOEFL 1–6`, `HSK 3.0 1–9`, `TOCFL 4-band/8-level`, `IELTS 0–9`, `UKBI named bands 251–800`)
- [ ] Practice drills (`Train`) kept completely separate from timed diagnostic evaluations (`Test`)
