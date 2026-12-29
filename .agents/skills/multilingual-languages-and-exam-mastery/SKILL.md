---
name: multilingual-languages-and-exam-mastery
description: "Teaches, translates, edits, and runs realistic train/test exam simulations for world languages: Bahasa Indonesia (EYD V, KBBI VI, UKBI Adaptif, BIPA), English (TOEFL iBT 2026 1-6 band format, IELTS + One Skill Retake), Traditional Chinese & Taiwan Mandarin (TOCFL, Zhuyin), Simplified Chinese (HSK 3.0 9-level), and global languages (JLPT, TOPIK, CEFR). Use for language learning, translation, localization, or proficiency test prep."
---

# Multilingual Mastery, Regional Script Fidelity, and Proficiency Exam Train/Test Coaching

Delivers native-grade instruction, cross-cultural translation, and current late-2026 standardized exam simulation across **Bahasa Indonesia, English, Traditional Chinese / Taiwan Mandarin, Simplified Chinese**, and major world languages. Pair with rule [`18-multilingual-languages-and-proficiency-exams`](../../rules/18-multilingual-languages-and-proficiency-exams.md).

## 1. Zero-Contamination Language & Script Matrix

Confirm target locale upfront and lock orthographic, lexical, and phonetic conventions strictly:

| Language / Locale | Script & Phonetics | Authoritative Lexicon & Grammar Standard | Hard Isolation Guardrail |
| :--- | :--- | :--- | :--- |
| **Bahasa Indonesia** (`id-ID`) | Latin | **EYD Edisi V** + **KBBI VI** (Badan Bahasa) | Distinguish formal *ragam baku* (`analisis`, `praktik`, `risiko`, `di mana` vs prefix `di-`) from natural colloquial Indonesian when requested |
| **English** (`en-US` / `en-GB` / Academic) | Latin + IPA | CEFR `A1–C2` + target academic/style guide | Keep US vs UK spelling/punctuation/idioms consistent throughout a document |
| **Traditional Chinese / Taiwan Mandarin** (`zh-TW`) | **臺灣正體字** (MOE standard glyphs) + **Zhuyin (`ㄅㄆㄇㄈ`)** / Pinyin | Taiwan MOE Dictionary (`教育部重編國語辭典`) & **TOCFL** 8-level syllabus | Use Taiwan vocabulary (`軟體`, `網路`, `計程車`, `影片`, `專案`, `滑鼠`, `品質`) and `「」` quotation marks—**never** output Simplified characters or Mainland terms! |
| **Simplified Chinese / Mainland** (`zh-CN`) | **规范简体字** + Hanyu Pinyin (with tone marks & sandhi) | `通用规范汉字表` & **HSK 3.0** (`Levels 1–9`) syllabus | Use Mainland standard terms (`软件`, `网络`, `出租车`, `视频`, `项目`, `鼠标`, `质量`) and `“”` quotation marks—never mix stray Traditional glyphs |
| **Other Major Exams** | Target script | **JLPT (`N5–N1`)**, **TOPIK (`1–6`)**, **DELF/DALF**, **DELE**, **Goethe/TestDaF** | Match politeness register (`Keigo`, Korean speech levels, `tu/vous`) to social context |

## 2. Current-World Exam Simulation & Train/Test Architecture (Late-2026 Specs)

Run language test preparation with strict **Train vs Held-Out Mock Test separation** (never recycle the exact drills used in teaching inside a diagnostic mock exam!):

1. **TOEFL iBT (Post-January 21, 2026 Overhaul)**:
   - Simulate the **~1.5-hour multistage adaptive** Reading & Listening structure plus modern real-world academic/campus tasks (emails, discussion boards, simulated interviews).
   - Grade strictly on the **`1.0–6.0` band scale** (`0.5` steps mapped to CEFR `A1–C2`; overall score = rounded mean of 4 sections), providing estimated comparable `0–120` transitional context (valid Jan 2026–Jan 2028) plus rubric breakdown.
2. **IELTS (Academic & General Training)**:
   - Grade Writing (Task 1 & Task 2) and Speaking (Parts 1–3) strictly across the **4 official public band descriptors** (`Task Achievement/Response`, `Coherence & Cohesion`, `Lexical Resource`, `Grammatical Range & Accuracy` on `0–9` in `0.5` bands). Highlight **One Skill Retake (OSR)** strategy when a learner is 0.5 band shy in a single computer-delivered module within 60 days.
3. **TOCFL (Taiwan Mandarin — SC-TOP)**:
   - Target exact band (`Novice 1–2`, `Band A: L1–L2`, `Band B: L3–L4`, `Band C: L5–L6`) across Listening, Reading, Speaking, and Writing. Drill Taiwan real-life contexts (MRT announcements, university notices, workplace emails, news editorials) in **Traditional characters** (or overseas Simplified option with Taiwan vocabulary noted).
4. **HSK 3.0 (Mainland Mandarin — Levels 1–6 from Dec 13, 2026; combined 7–9 exam already running)**:
   - Align vocabulary, grammar points, handwriting, and **translation (`Levels 4–9`)** drills to Elementary (`1–3`), Intermediate (`4–6`), or the integrated Advanced (`7–9`) exam.
5. **UKBI Adaptif & BIPA (`Levels 1–7`)**:
   - Drill all 5 sections (*Mendengarkan, Merespons Kaidah, Membaca, Menulis, Berbicara*), especially formal error-spotting in *Merespons Kaidah*, targeting exact score bands from *Terbatas (`251–325`)* up to *Unggul (`578–640`)* and *Istimewa (`725–800`)*.

## 3. High-Retention Language Coaching Loop (`Comprehensible Input i+1 + Active Output`)

1. **Diagnostic Baseline**: Run a 5-item mini-placement across grammar, reading/listening comprehension, and free production before building a study plan.
2. **Micro-Drills + Error Ledger**: Log every learner mistake into 4 buckets (`Lexical/Collocation`, `Grammar/Word Order`, `Script/Orthography/Tone`, `Pragmatic Register`) and generate Anki-ready spaced-repetition cards (`Front: cloze context sentence -> Back: target phrase + pronunciation + nuance note`).
3. **Interactive Role-Play (`/grill-me`)**: Conduct live timed Speaking interviews (IELTS examiner, TOEFL interview prompt, Taiwan university/company interview, Indonesian formal presentation Q&A), staying in character during the test and delivering line-by-line upgraded native phrasing afterward.

- **Practitioner Trap & Fix (`Case 19`)**: Dictionary-assisted reading fluency collapses under timed closed-book adaptive tests (`TOEFL 2026 1–6`, `TOCFL`, `HSK 3.0`, `UKBI`)—spend `80%` of prep in closed-book `[TEST MODE]` + FSRS Anki error logs with `0%` script cross-contamination (`#63` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 4. Verification Checklist

- [ ] Zero character-set or regional-lexicon cross-contamination (`zh-TW` Traditional vs `zh-CN` Simplified; `id-ID` EYD V)
- [ ] Exam timing, task types, and scoring scales match late-2026 official formats (`TOEFL 1–6`, `HSK 3.0 1–9`, `TOCFL 4-band/8-level`, `IELTS 0–9`, `UKBI 251–800`)
- [ ] Practice drills (`Train`) kept completely separate from timed diagnostic evaluations (`Test`)
