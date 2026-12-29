> ## 🔬 Accessible & Script-Preserving Research Fork (`Borealiscodes/awesome-sanskrit-fork`)
>
> **Maintainer:** Borealis Serenity Hedling ([`@Borealiscodes`](https://github.com) • ORCID: `0009-0004-7968-5707`)  
> **Upstream Repository:** [`codefordharma/awesome-sanskrit`](https://github.com/codefordharma/awesome-sanskrit) *(unmaintained upstream; legacy raw list removed from this fork to prevent duplicate entries and screen-reader clutter)*  
> **Status:** **Stable Baseline (`v1.0`)** — Structurally audited for screen readers; items marked `[⚠ Manual Check]` require periodic human verification.  
> **Roadmap & Audit Spec:** [`ACCESSIBILITY_ROADMAP.md`](./ACCESSIBILITY_ROADMAP.md)  
>
> ### Purpose of This Fork
> This research fork adapts the upstream community directory into a **screen-reader-friendly, script-transparent, and offline-verifiable index** for Sanskrit and South Asian writing systems. Rather than treating Sanskrit, Devanagari (देवनागरी), regional historical scripts, and Latin IAST as interchangeable strings, this fork upgrades the directory with concrete technical and editorial accessibility standards:
>
> * **Screen-Reader Usability (`WCAG 2.2 AA/AAA`):** Replacing raw bare URLs (`https://...`) with descriptive `[Resource Name](URL)` links and short summaries so assistive technologies announce meaningful titles rather than reading URLs character-by-character.
> * **Script & Format Tagging:** Explicitly labeling resources by script and modality—`[Devanagari]`, `[Multi-Script]` (Śāradā, Grantha, Bengali–Assamese, Malayalam, Telugu, Kannada), `[IAST]`, `[Audio]`, and `[FOSS]`—so learners know what encoding and tools to expect before clicking.
> * **Zero-Tofu Font & Encoding Guidance:** Documenting open-source complex-script font setups (`Noto Sans Devanagari`, `Noto Serif Grantha`) so readers on Linux, Android, and constrained ARM64 edge devices do not encounter missing-glyph "tofu" boxes (`□`).
> * **Structural Navigation:** Adding a top-level Table of Contents with jump links and grouping long lists (such as the 60+ educational institutes) by region so keyboard and screen-reader users can navigate efficiently.
> * **Automated CI Link & Script Hygiene (`tools/audit_links.py`):** Running zero-dependency Python checks in GitHub Actions to detect bare URLs, duplicate entries, insecure `http://` links, dead domains, and accidental deletion of Devanagari (`U+0900–U+097F`) Unicode characters.
> * **Link-Rot & Domain-Takeover Case Study (`holybooks.com`):** During our initial audit, we discovered that all eight `holybooks.com` scripture links from the upstream repository now resolve to an unrelated Malaysian online-casino affiliate site (`2026` domain takeover)—an ironic real-world lesson in digital impermanence (*anityatā*). Those compromised URLs were replaced with verified public-domain mirrors (`sacred-texts.com`, `archive.org`, and `onlinebooks.library.upenn.edu`), underscoring why curated directories require active link hygiene and periodic `[⚠ Manual Check]` reviews.

---

---


# ॐ Awesome Sanskrit (`संस्कृतम्`)

[![Accessibility & Script Audit](https://github.com)](https://github.com)

> **A curated, screen-reader-accessible directory of Sanskrit (`संस्कृतम्`) learning portals, classical texts, dictionaries, academic institutions, and open-source (`FOSS`) tools.**

---

## 1. The Nature & Scope of Sanskrit

**Sanskrit (`संस्कृतम्`, *Saṃskṛtam* — "refined, perfected, well-formed")** is a classical language with an unbroken oral, literary, scientific, and philosophical tradition spanning over three millennia. Systematized in Pāṇini's *Aṣṭādhyāyī* (`अष्टाध्यायी`), its generative root-based (*dhātu*) morphology, phonetic exactness (*śikṣā*), and metrical architecture (*chandas*) make it both a living medium of recitation and a rich domain for computational linguistics.

Rather than belonging to a single genre or school, Sanskrit encompasses an immense, non-hierarchical ecosystem of human inquiry:

* **Vedic Literature (`वेदः`):** The four *Saṃhitās* (*Ṛg*, *Yajur*, *Sāma*, *Atharva*), *Brāhmaṇas*, *Āraṇyakas*, and *Upaniṣads*, preserved through rigorous oral recitation traditions.
* **Śāstra & Scientific Treatises (`शास्त्रम्`):** Foundational works across grammar (*Vyākaraṇa*), logic (*Nyāya*), linguistics (*Nirukta*), mathematics and astronomy (*Gaṇita* & *Jyotiṣa*), medicine (*Āyurveda*), statecraft (*Arthaśāstra*), and aesthetics (*Nāṭyaśāstra*).
* **Darśana (`दर्शनम्`):** Pluralistic philosophical traditions—including *Sāṃkhya*, *Yoga*, *Nyāya*, *Vaiśeṣika*, *Mīmāṃsā*, and *Vedānta*—alongside Buddhist and Jain Sanskrit canonical literature.
* **Itihāsa, Purāṇa & Kāvya (`इतिहासः`, `पुराणम्`, `काव्यम्`):** The monumental epics (*Rāmāyaṇa* and *Mahābhārata*), cosmological narratives, classical drama (*nāṭaka*), lyric poetry, and *stotra* hymnody.

> **Curator's Note on Entry Points:** Every learner enters this ocean through a different tributary. My own gateway into Vedic texts was the *Bhagavad Gītā* (`भगवद्गीता`), which frames human engagement through three complementary orientations—**Karma Yoga** (`कर्मयोगः`, disciplined action), **Bhakti Yoga** (`भक्तियोगः`, devotion and recitation), and **Jñāna Yoga** (`ज्ञानयोगः`, analytical and contemplative inquiry). Those lenses remain useful touchstones, alongside the many linguistic, literary, and scientific pathways indexed below.

### Accessibility & Script Key
Every resource in this guide is tagged with its script and format support:
* `[Devanagari]` — Native Devanagari script (`देवनागरी`)
* `[IAST]` — International Alphabet of Sanskrit Transliteration
* `[Multi-Script]` — Dynamic conversion across Indic scripts (Grantha, Telugu, Tamil, Kannada, Bengali, etc.)
* `[Audio]` — Recitation, pronunciation guides, or spoken Sanskrit
* `[FOSS]` — Free and open-source software, datasets, or offline tools


### Accessibility & Script Key
Every resource in this guide is tagged with its script and format support:
* `[Devanagari]` — Native Devanagari script (`देवनागरी`)
* `[IAST]` — International Alphabet of Sanskrit Transliteration
* `[Multi-Script]` — Dynamic conversion across Indic scripts (Grantha, Telugu, Tamil, Kannada, Bengali, etc.)
* `[Audio]` — Recitation, pronunciation guides, or spoken Sanskrit
* `[FOSS]` — Free and open-source software, datasets, or offline tools

---

## Table of Contents
* [1. The Nature of Sanskrit & Its Three Classical Pathways](#1-the-nature-of-sanskrit--its-three-classical-pathways)
* [2. Websites, Dictionaries & Digital Archives](#2-websites-dictionaries--digital-archives) 
* [3. Classical Texts & Books](#3-classical-texts--books) 
* [4. Structured Courses & Spoken Sanskrit](#4-structured-courses--spoken-sanskrit) 
* [5. Scholars, Educators & Communities](#5-scholars-educators--communities) 
* [6. Universities & Research Institutes (By Region)](#6-universities--research-institutes-by-region) 
* [7. Open-Source Projects & Computational Tools (`FOSS`)](#7-open-source-projects--computational-tools-foss) 
* [8. Complex-Script Font & Offline Setup](#8-complex-script-font--offline-setup) 

---

## 2. Websites, Dictionaries & Digital Archives

### Core Learning Portals & Grammar Guides
* [LearnSanskrit.org](https://learnsanskrit.org) — Comprehensive Sanskrit lessons, vocabulary, and reference tools for all levels. `[Devanagari]` `[IAST]`
* [LearnSanskrit.org — Complete Grammar Guide](https://www.learnsanskrit.org/guide/) — Structured walkthrough of Sanskrit phonology, sandhi, verb conjugation, and nominal declension. `[Devanagari]` `[IAST]`
* [LearnSanskrit.cc](https://www.learnsanskrit.cc/) — Bite-sized online Sanskrit lessons, grammar notes, and beginner exercises. `[Devanagari]` `[IAST]`
* [Samskrit Tutorial](https://www.samskrittutorial.in/) — Interactive CBSE/NCERT-aligned Sanskrit textbooks, video lessons, and audio pronunciation guides. `[Devanagari]` `[Audio]`
* [Omniglot — Sanskrit Writing System & Pronunciation](https://omniglot.com/writing/sanskrit.htm) — Overview of Devanagari script mechanics, phonology, and sample texts with audio. `[Devanagari]` `[IAST]` `[Audio]`
* [IIT Kanpur CCE Sanskrit Course](https://www.iitk.ac.in/cce/courses/21-22/sanskrit/) — `[⚠ 404 — Needs Archive/Replacement]` Historical Continuing Education course page from IIT Kanpur.
* *See also:* [Learn Sanskrit Online](#4-structured-courses--spoken-sanskrit) and [Samskrita Bharati](#4-structured-courses--spoken-sanskrit) under Structured Courses.

### Dictionaries, Lexicons & Morphological Analyzers
* [Cologne Digital Sanskrit Dictionaries](https://www.sanskrit-lexicon.uni-koeln.de/) — Scholarly lexicon portal hosting Monier-Williams, Apte, Böhtlingk, and 30+ searchable Sanskrit dictionaries. `[Devanagari]` `[IAST]`
* [Sanskrit Dictionary](https://www.sanskritdictionary.com/) — `[⚠ Manual Check]` Bidirectional Sanskrit-English lookup supporting Devanagari, IAST, and Harvard-Kyoto input. `[Devanagari]` `[IAST]`
* [INRIA Sanskrit Heritage Platform](https://sanskrit.inria.fr/) — Computational linguistics suite offering a Sanskrit morphological reader, sandhi splitter, lemmatizer, and dictionary. `[Devanagari]` `[IAST]` `[FOSS]`
* [INRIA Sanskrit Heritage Portal (Legacy Subpage)](https://sanskrit.inria.fr/portal.html) — `[⚠ 500 Server Error — Use main INRIA platform above]` Direct link to the legacy portal frame.
* [Online Translation Pro — Sanskrit to English](https://www.onlinetranslationpro.com/sanskrit-to-english-translation) — Web-based machine translation utility for quick Sanskrit-to-English drafting. `[Devanagari]`

### Digital Text Archives & Scriptural Portals
* [Sanskrit Documents Collection](https://sanskritdocuments.org/) — `[⚠ Manual Check]` Volunteer-maintained repository of thousands of stotras, Vedic texts, Upaniṣads, and subhāṣitas with dynamic script switching. `[Multi-Script]` `[Devanagari]` `[IAST]`
* [Vālmīki Rāmāyaṇa Mirror (Sanskrit Documents)](https://sanskritdocuments.org/mirrors/ramayana/valmiki.htm) — `[⚠ Manual Check]` Complete *śloka*-by-*śloka* edition of Vālmīki's *Rāmāyaṇa* with grammatical parsing and English translation. `[Devanagari]` `[IAST]`
* [IITK Śrīmad Bhagavad Gītā Supersite (Chapter 1, Verse 1)](https://www.gitasupersite.iitk.ac.in/srimad?language=dv&field_chapter_value=1&field_nsutra_value=1) — Interactive verse-by-verse *Bhagavad Gītā* portal with classical commentaries (*bhāṣyas*), multi-script text, and audio chanting. `[Multi-Script]` `[Devanagari]` `[Audio]`
* [ePustakalay — Free Sanskrit Books & PDFs](https://epustakalay.com/sanskrit-books/) — Downloadable digital library of classical Sanskrit literature, commentaries, and grammar manuals. `[Devanagari]`
* [Sanskrit Web — Yajurveda & Vedic Recensions](https://sanskritweb.net) — `[⚠ Verify HTTPS]` Digitized *Yajurveda* texts, *padapāṭha* editions, and scholarly research files. `[Devanagari]` `[IAST]`
* [Hindu Website — Sanskrit Links Directory](https://www.hinduwebsite.com/general/sanskrit_links.asp) — Curated index of Sanskrit scripture translations, glossaries, and introductory study resources. `[IAST]`
* [Sanskrit & Indology Websites Directory (`samskrutam.com`)](http://sanskrit.samskrutam.com/en.sanskrit-indology-directory-websites.ashx) — `[⚠ Timed Out — Needs Archive/Removal]` Legacy directory of Sanskrit and Indology portals.
* [Samskrutam.com Main Portal](http://sanskrit.samskrutam.com/en.MainPage.ashx) — `[⚠ Timed Out — Needs Archive/Removal]` Legacy Sanskrit learning and community hub.

### Keyboards, Fonts & Cultural Guides
* [Lexilogos Devanagari & Sanskrit Keyboard](https://www.lexilogos.com/keyboard/sanskrit_devanagari.htm) — Browser-based virtual keyboard for typing Devanagari and IAST diacritics without OS layout setup. `[Devanagari]` `[IAST]`
* [Font Meme — Sanskrit Calligraphy & Fonts](https://fontmeme.com/sanskrit/) — `[⚠ Manual Check]` Preview generator and download catalog for Devanagari and Sanskrit-style typefaces. `[Devanagari]`
* [Gaiea Sanskrit](https://www.gaieasanskrit.com/) — Musical Sanskrit renditions, mantra pronunciation workshops, and guided vocal courses. `[Devanagari]` `[IAST]` `[Audio]`
* [Yoga Journal — 40 Common Sanskrit Words for Yogis](https://www.yogajournal.com/yoga-101/sanskrit/40-common-sanskrit-words-for-yogis/) — Accessible pronunciation and meaning guide for foundational yoga terminology. `[IAST]`

### National Sanskrit Universities & Research Portals
* [Central Sanskrit University (`संस्कृतम्`)](https://www.sanskrit.nic.in/) — India's premier multi-campus central university for Sanskrit education, distance learning (*Mukta Swadhyaya Peetham*), and publications. `[Devanagari]`
* [Central Sanskrit University — Projects & Schemes Portal](https://sanskrit.nic.in/project.php) — Official portal for Sanskrit promotion schemes, grants, and digital preservation projects. `[Devanagari]`
* [National Sanskrit University, Tirupati](https://nsktu.ac.in/) — Central university specializing in traditional *śāstras*, Āgamas, and modern Sanskrit pedagogy. `[Devanagari]`
* [Shri Jagannath Sanskrit University, Puri](https://sjsv.nic.in/) — State university in Odisha dedicated to classical Sanskrit literature, Vedic studies, and traditional *śāstras*. `[Devanagari]`
* [Sree Sankaracharya University of Sanskrit, Kalady](https://ssus.ac.in/) — Multi-campus state university in Kerala offering undergraduate through doctoral programs in Sanskrit and Indology. `[Devanagari]`
* [Sri Aurobindo International Institute of Educational Research (SAIIER — Auroville)](https://sri.auroville.org/) — Educational research initiative supporting Sanskrit and Indian cultural studies in Auroville.
* [Sanskriti School, New Delhi](https://www.sanskritischool.edu.in/) — K–12 educational institution portal.

---

## 3. Classical Texts & Books

> **Domain Security Notice:** All eight legacy `holybooks.com` links from the upstream repository have been replaced with clean, verified public-domain editions below because `holybooks.com` now serves unrelated commercial gambling pages.
- [The Gambler's Lament — *Ṛgveda* 10.34 (*Akṣa Sūkta*, Ralph T.H. Griffith Translation — Sacred Texts)](https://sacred-texts.com/book/the-rig-veda/rig-veda-book-10-hymn-xxxiv-dice-etc) — A 14-verse Vedic monologue in which a ruined dice player describes the irresistible pull of the brown *Vibhīdaka* nuts (*"cold themselves, they burn the heart to ashes"*), concluding with the solar deity Savitṛ's counsel to abandon the gaming board and cultivate one's own land instead (*akṣair mā dīvyaḥ kṛṣim it kṛṣasva*). `[IAST]`
  - **Curator's Easter Egg:** Included both as a classic literary entry point and as an ironic nod to the 2026 `holybooks.com` casino takeover above—proving that even when ancient scriptures get hijacked by modern gambling portals, the *Ṛgveda* already wrote the original cautionary tale three millennia ago.


### Vedas & Upaniṣads (`वेदः` & `उपनिषदः`)
* [The Ṛgveda Saṃhitā (Ralph T.H. Griffith Translation — Sacred Texts)](https://sacred-texts.com/book/the-rig-veda) — Complete 10-*maṇḍala* English translation of the *Ṛgveda* (`ऋग्वेदः`) cross-linked with Sanskrit text. `[IAST]`
* [The Principal Upaniṣads (Max Müller Translation, SBE 1 — Sacred Texts)](https://sacred-texts.com/book/the-upanishads-part-1-sbe01) — Core Vedāntic dialogues (*Chāndogya*, *Kena*, *Aitareya*, *Kauṣītaki*, and *Īśa* Upaniṣads). `[IAST]`

### Epics & Purāṇas (`इतिहासः` & `पुराणम्`)
* [Śrīmad Bhagavad Gītā (Swami Swarupananda Translation — Sacred Texts)](https://sacred-texts.com/book/srimad-bhagavad-gita) — Complete 18-chapter English translation of the *Bhagavad Gītā* (`भगवद्गीता`). `[IAST]`
* [The Mahābhārata (Kisari Mohan Ganguli Translation — Internet Archive / UPenn Index)](https://onlinebooks.library.upenn.edu/webbin/book/lookupname?key=Ganguli%2C%20Kisari%20Mohan) — Index to the unabridged 18-*parva* public-domain English translation of Vyāsa's *Mahābhārata* (`महाभारतम्`).
* [Vālmīki Rāmāyaṇa Digital Edition (Sanskrit Documents Mirror)](https://sanskritdocuments.org) — `[⚠ Manual Check]` Complete *śloka*-by-*śloka* edition of Vālmīki's *Rāmāyaṇa* (`रामायणम्`) with grammatical breakdown and English translation. `[Devanagari]` `[IAST]`
* [The Viṣṇu Purāṇa (H.H. Wilson Translation — Sacred Texts)](https://sacred-texts.com/book/the-vishnu-purana) — Classical English translation with comparative notes on *Purāṇic* cosmology and genealogies (`पुराणानि`). `[IAST]`

### Śāstra, Yoga & Tantra (`शास्त्रम्`, `योगः` & `तन्त्रम्`)
* [The Yoga Sūtras of Patañjali (Charles Johnston Translation — Sacred Texts)](https://sacred-texts.com/book/the-yoga-sutras-of-patanjali) — Complete four-*pāda* translation and commentary on Patañjali's *Yoga Sūtras* (`योगसूत्रम्`).
* [The Laws of Manu / Manusmṛti (George Bühler Translation — Sacred Texts)](https://sacred-texts.com/book/the-laws-of-manu) — Annotated 12-chapter English translation of the *Mānava Dharmaśāstra* (`मनुस्मृतिः`). `[IAST]`
* [Kauṭilya's Arthaśāstra (R. Shamasastry Translation — Internet Archive)](https://archive.org/details/in.gov.ignca.900) — Foundational Sanskrit treatise on statecraft, governance, and political economy (`अर्थशास्त्रम्`). `[IAST]`
* [Tantric Texts Series (Edited by Arthur Avalon / Sir John Woodroffe — Internet Archive)](https://archive.org/details/Tantric_Texts_Series_Edited_by_Arthur_Avalon_John_Woodroffe) — 21-volume collection of classical Sanskrit *Tantra* and *Āgama* texts (`तन्त्रम्`). `[Devanagari]` `[IAST]`

### Textbooks, Academic Courses & Book Search
* [NCERT Sanskrit Textbooks (`रुचिरा`, `शेमुषी`, `भास्वती`)](https://ncert.nic.in) — `[⚠ Manual Check]` Official free PDF Sanskrit textbooks from India's National Council of Educational Research and Training (Classes 6–12). `[Devanagari]`
* [Coursera — Sanskrit for Beginners Courses](https://coursera.org) — Search index of university-backed introductory Sanskrit courses and specializations.
* [Google Books — Sanskrit Literature & Reference Catalog](https://google.com) — Searchable index of digitized Sanskrit grammars, dictionaries, and scholarly editions.



---

## 4. Structured Courses & Spoken Sanskrit

* [Sanskrit Studies (Vyaas Houston / American Sanskrit Institute)](https://sanskritstudies.org) — Immersion workshops, *Bhagavad Gītā* recitation programs, and Devanagari pronunciation training. `[Devanagari]` `[IAST]` `[Audio]`
* [Learn Sanskrit Online](https://learnsanskritonline.com) — Self-paced beginner-to-intermediate Sanskrit lessons covering conversational phrases, grammar, and script reading. `[Devanagari]` `[IAST]`
* [Samskrita Bharati (`संस्कृतभारती`)](https://samskritabharati.in) — Global movement teaching conversational *Spoken Sanskrit* (*Sambhāṣaṇa Śibiram*) through immersion camps, correspondence courses, and publications. `[Devanagari]` `[Audio]`
* [Chinmaya International Foundation (CIF) — Sanskrit & Vedānta Courses](https://chinfo.org) — Home-study and online foundation courses in Sanskrit grammar, *Bhagavad Gītā*, and *Upaniṣads*. `[Devanagari]` `[IAST]`
* [Sanskrit Video Lessons Channel (YouTube)](https://youtube.com) — Video lecture series covering introductory Sanskrit grammar, pronunciation, and classical verse reading. `[Devanagari]` `[Audio]`
* [University of Chicago — Department of South Asian Languages and Civilizations (SALC)](https://uchicago.edu) — `[⚠ 404 — Needs Archive/Replacement]` Academic Sanskrit program overview from the University of Chicago.
* *See also:* [Central Sanskrit University (`संस्कृतम्`)](#national-sanskrit-universities--research-portals) for degree and distance-learning (*Mukta Swadhyaya Peetham*) programs.

---

## 5. Scholars, Educators & Open-Source Contributors

### Authors & Educators
* [Dr. David Frawley (Pandit Vamadeva Shastri)](https://twitter.com) — Vedic scholar and author writing on Vedic literature, *Āyurveda*, and classical Sanskrit traditions.

### Computational Linguistics & Open-Source Maintainers (`FOSS`)
* [Oliver Hellwig (`OliverHellwig/sanskrit`)](https://github.com) — Digital Corpus of Sanskrit (`DCS`), dependency treebanks, and computational philology datasets. `[IAST]` `[FOSS]`
* [Sanskrit Programmers (`sanskrit/sanskrit`)](https://github.com) — Collaborative repository of Sanskrit digital libraries, structured text corpora, and parsing utilities. `[Devanagari]` `[IAST]` `[FOSS]`
* [Shreevatsa R (`shreevatsa/sanskrit`)](https://github.com) — Open-source scripts and utilities for Sanskrit text processing, meter (*chandas*) analysis, and transliteration. `[Devanagari]` `[IAST]` `[FOSS]`
* [Karthik Madathil (`kmadathil/sanskrit_parser`)](https://github.com) — Python morphological analyzer, sandhi splitter, and lexical parser for Sanskrit. `[Devanagari]` `[IAST]` `[FOSS]`
* [Indic-Dict (`indic-dict/stardict-sanskrit`)](https://github.com) — Offline StarDict-formatted Sanskrit dictionaries (Monier-Williams, Apte, Vācaspatyam, Śabdakalpadruma) for desktop and mobile readers. `[Devanagari]` `[IAST]` `[FOSS]`
* [Gaurav Arora (`goru001/nlp-for-sanskrit`)](https://github.com) — Natural Language Processing (`NLP`) models, tokenizers, and language-modeling notebooks for Sanskrit. `[Devanagari]` `[FOSS]`
* [Prashant Tripathi (`ptprashanttripathi`)](https://github.com) — Open-source contributor maintaining Indian language and Sanskrit developer tools. `[FOSS]`

---

## 6. Universities & Research Institutes (By Region)

> **Upstream Continuity Note:** This institutional directory is preserved from the original upstream `awesome-sanskrit` repository (last updated ~3 years ago). Several legacy Indian university names listed below have since been unified or renamed by Acts of Parliament—most notably **Rashtriya Sanskrit Sansthan** (now [Central Sanskrit University](https://sanskrit.nic.in)) and **Rashtriya Sanskrit Vidyapeetha, Tirupati** (now [National Sanskrit University](https://nsktu.ac.in)). Both historical and updated institutional titles are noted below for clarity.

These institutions offer structured degree programs (B.A. / *Śāstrī*, M.A. / *Ācārya*, and Ph.D. / *Vidyāvāridhi*) across classical Sanskrit disciplines—including **Vedas (`वेदः`)**, **Vyākaraṇa (`व्याकरणम्` — Grammar)**, **Mīmāṃsā (`मीमांसा`)**, **Nyāya (`न्यायः` — Logic)**, and **Jyotiṣa (`ज्योतिषम्`)**—alongside regional *gurukulas* across India and international centers.

<details>
<summary><strong>North India (Delhi, Uttar Pradesh, Uttarakhand, Haryana & Bihar) — 11 Institutions</strong></summary>

* **Central Sanskrit University (formerly Rashtriya Sanskrit Sansthan)** — New Delhi *(Headquarters)*
* **Shri Lal Bahadur Shastri National Sanskrit University (formerly Shri Lal Bahadur Shastri Rashtriya Sanskrit Vidyapeetha)** — New Delhi
* **Indian Institute of Technology (IIT) Delhi — Department of Sanskrit Studies** — New Delhi
* **Vishwa Adhyayan Kendra** — New Delhi
* **Banaras Hindu University (BHU)** — Varanasi, Uttar Pradesh
* **Sampurnanand Sanskrit University** — Varanasi, Uttar Pradesh
* **International Sanskrit Research Academy** — Varanasi, Uttar Pradesh
* **Gurukula Kangri Vishwavidyalaya** — Haridwar, Uttarakhand
* **Maharishi Markandeshwar University** — Ambala, Haryana
* **Maharshi Valmiki Sanskrit University** — Kaithal, Haryana *(listed as Bihar in upstream snapshot)*

</details>

<details>
<summary><strong>South India (Kerala, Tamil Nadu, Karnataka & Andhra Pradesh) — 23 Institutions</strong></summary>

* **Sree Sankaracharya University of Sanskrit** — Kalady, Kerala
* **Chinmaya Vishwavidyapeeth (Chinmaya University)** — Ernakulam, Kerala
* **Chinmaya Vishwavidyapeeth — School of Kalā and Indian Performing Arts** — Ernakulam, Kerala
* **The Chinmaya International Foundation (CIF)** — Veliyanad, Ernakulam, Kerala
* **Central Sanskrit University — Guruvayoor Campus (formerly Rashtriya Sanskrit Sansthan, Thrissur)** — Thrissur, Kerala
* **International Institute of Sanskrit and Yogic Studies** — Kerala
* **Center for Traditional Education and Culture** — Kerala
* **National Sanskrit University (formerly Rashtriya Sanskrit Vidyapeetha)** — Tirupati, Andhra Pradesh
* **Central Sanskrit University — Tirupati Campus (formerly Rashtriya Sanskrit Sansthan, Tirupati)** — Tirupati, Andhra Pradesh
* **Sri Venkateswara Vedic University** — Tirupati, Andhra Pradesh
* **Sri Sathya Sai University for Human Excellence** — Kalaburagi, Karnataka *(listed as Andhra Pradesh in upstream snapshot)*
* **Vaidic Vidya Gurukulam** — Andhra Pradesh
* **Sri Chandrasekharendra Saraswathi Viswa Mahavidyalaya (SCSVMV)** — Kanchipuram, Tamil Nadu
* **Tamil Nadu Sanskrit University** — Thanjavur, Tamil Nadu
* **Madurai Kamaraj University** — Madurai, Tamil Nadu
* **Rashtriya Sanskrit Mahavidyalaya** — Tiruchirapalli, Tamil Nadu
* **Institute of Sanskrit and Indological Studies, University of Mysore** — Mysuru, Karnataka
* **Shri Veda Bharathi** — Bengaluru, Karnataka
* **Sri Sri Ravi Shankar Vidya Mandir Trust** — Bengaluru, Karnataka
* **Sri Vyasa Veda Vidya Peetham** — Karnataka

</details>

<details>
<summary><strong>West & Central India (Maharashtra, Gujarat, Rajasthan, Madhya Pradesh & Chhattisgarh) — 16 Institutions</strong></summary>

* **Kavikulaguru Kalidas Sanskrit University** — Ramtek, Maharashtra
* **Rashtrasant Tukadoji Maharaj Nagpur University** — Nagpur, Maharashtra
* **Jnanapravaha Mumbai** — Mumbai, Maharashtra
* **K J Somaiya Bharatiya Sanskriti Peetham** — Mumbai, Maharashtra
* **International Vedic Vision Research Foundation** — Maharashtra
* **Advaita Academy** — Maharashtra
* **Shree Somnath Sanskrit University** — Veraval, Gujarat
* **Bhartiya Sanskriti Darshan Trust** — Gujarat
* **Jagadguru Ramanandacharya Rajasthan Sanskrit University (Rajasthan Sanskrit University)** — Jaipur, Rajasthan
* **Central Sanskrit University — Jaipur Campus (formerly Rashtriya Sanskrit Sansthan, Jaipur)** — Jaipur, Rajasthan
* **Maharshi Dayanand Saraswati University** — Ajmer, Rajasthan
* **Maharshi Sandipani Rashtriya Vedavidya Pratishthan** — Ujjain, Madhya Pradesh
* **Maharshi Panini Sanskrit Evam Vedic Vishwavidyalaya** — Ujjain, Madhya Pradesh
* **Central Sanskrit University — Bhopal Campus (formerly Rashtriya Sanskrit Sansthan, Bhopal)** — Bhopal, Madhya Pradesh
* **Shri Jaya Shankar Prasad Sanskrit Vishvavidyalaya** — Chhattisgarh

</details>

<details>
<summary><strong>East India (Odisha & West Bengal) — 7 Institutions</strong></summary>

* **Shri Jagannath Sanskrit Vishvavidyalaya** — Puri, Odisha
* **Central Sanskrit University — Shri Sadashiv Campus (formerly Rashtriya Sanskrit Sansthan / Vidyapeeth, Puri)** — Puri, Odisha
* **Sri Sri University** — Cuttack, Odisha
* **Shri Shankaracharya University of Sanskrit** — Bhubaneswar, Odisha
* **The Sanskrit College and University** — Kolkata, West Bengal
* **Central Sanskrit University — Kolkata Campus (formerly Rashtriya Sanskrit Sansthan, Kolkata)** — Kolkata, West Bengal

</details>

<details>
<summary><strong>International Centers (USA & United Kingdom) — 4 Institutions</strong></summary>

* **Oxford Centre for Hindu Studies (OCHS)** — Oxford, United Kingdom
* **Centre for Indic Studies, University of Massachusetts Dartmouth** — Massachusetts, USA
* **Maharishi International University (formerly Maharishi University of Management)** — Fairfield, Iowa, USA
* **American Institute of Vedic Studies** — Santa Fe, New Mexico, USA

</details>


## 7. Open-Source Projects & Computational Tools (`FOSS`)

### Programming Languages & Developer Environments
* [Vedic Programming Language (`vedic-lang/vedic`)](https://github.com/vedic-lang/vedic) — Rust-based interpreter allowing developers to write modern programs using Sanskrit keywords and Devanagari syntax. `[Devanagari]` `[FOSS]`
* [Vedic Online IDE (`vedic-lang/vedic-ide`)](https://github.com/vedic-lang/vedic-ide) — Web-based interactive development environment for writing and running Vedic Sanskrit code in the browser. `[Devanagari]` `[FOSS]`

### Morphological Parsers, Sandhi & Prosody (`Chandas`)
* [Morpheus Sanskrit (`mbykov/morpheus-sanskrit`)](https://github.com/mbykov/morpheus-sanskrit) — Node.js compound (*samāsa*) splitter and morphological analyzer supporting Devanagari and SLP1 input. `[Devanagari]` `[FOSS]`
* [Sanskrit Sandhi Rules (`mbykov/sandhi`)](https://github.com/mbykov/sandhi) — Node.js module implementing classical external *sandhi* joining and splitting rules. `[Devanagari]` `[FOSS]`
* [Chanda — Sanskrit Meter Analyzer (`hrishikeshrt/chanda`)](https://github.com/hrishikeshrt/chanda) — Computational prosody tool for identifying Sanskrit poetic meters (*chandas*) and *gaṇa* patterns. `[Devanagari]` `[IAST]` `[FOSS]`
* [Smart Sanskrit Annotator (`iamdsc/smart-sanskrit-annotator`)](https://github.com/iamdsc/smart-sanskrit-annotator) — Python/Django machine-learning web application for morphological tagging and word-level annotation. `[Devanagari]` `[FOSS]`
* [Sanskrit Transliterator (`ThamaluM/sanskrit-translit`)](https://github.com/ThamaluM/sanskrit-translit) — Lightweight transliteration utility for converting Sanskrit across script encodings. `[Devanagari]` `[IAST]` `[FOSS]`

### Corpora, Textual Alignment & AI / Speech (`NLP` & `TTS`)
* [AI4Bhārat (`AI4Bharat`)](https://github.com/AI4Bharat) — Open-source Indic NLP, speech recognition, translation (`IndicTrans2`), and annotation suites supporting Sanskrit. `[Devanagari]` `[Audio]` `[FOSS]`
* [Itihāsa Translation Dataset (`rahular/itihasa`)](https://github.com/rahular/itihasa) — Large-scale parallel corpus of 93,000 Sanskrit *ślokas* from the *Rāmāyaṇa* and *Mahābhārata* paired with English translations. `[Devanagari]` `[FOSS]`
* [Sanskrit Text Alignment (`chchch/sanskrit-alignment`)](https://github.com/chchch/sanskrit-alignment) — Sequence alignment (*helayo*) and phylogenetic stemma reconstruction tools for critical editions of Sanskrit manuscripts. `[Devanagari]` `[IAST]` `[FOSS]`
* [Brucheion Manuscript Curation (`tylergneill/Brucheion_tgn`)](https://github.com/tylergneill/Brucheion_tgn) — Digital philology environment for transcribing, aligning, and editing Sanskrit manuscript witnesses. `[IAST]` `[FOSS]`
* [Sanskrit Text-to-Speech (`SameeraMurthy/sanskrit-tts`)](https://github.com/SameeraMurthy/sanskrit-tts) — Speech synthesis project generating spoken audio from Devanagari Sanskrit text. `[Devanagari]` `[Audio]` `[FOSS]`

### Offline Dictionaries, Readers & Learning Apps
* [Desktop Sanskrit-English Dictionary (`snskrt/desktop-dict`)](https://github.com/snskrt/desktop-dict) — Cross-platform Electron desktop app bundling offline Monier-Williams and Apte SQLite databases from Cologne Lexicon. `[Devanagari]` `[IAST]` `[FOSS]`
* [Sanskrit Dict CLI (`hemanth/sanskrit-dict`)](https://github.com/hemanth/sanskrit-dict) — Node.js command-line and library utility for quick Sanskrit word definitions. `[FOSS]`
* [Vālmīki Rāmāyaṇa Web Edition (`svenkatreddy/Ramayana_Book`)](https://github.com/svenkatreddy/Ramayana_Book) — Static reader for all 24,000 verses of Vālmīki's *Rāmāyaṇa* with verse-aligned English, Hindi, and Telugu translations. `[Devanagari]` `[Multi-Script]` `[FOSS]`
* [Bhagavad Gītā Web App (`WebApps4u/bhagavad-gita`)](https://github.com/WebApps4u/bhagavad-gita) — Open-source web reader for browsing *Bhagavad Gītā* chapters and verses. `[Devanagari]` `[FOSS]`
* [VidVan (`saurabhhere/VidVan`)](https://github.com/saurabhhere/VidVan) — Open-source Sanskrit knowledge and study application. `[Devanagari]` `[FOSS]`
* [Sanskritam (`mrpirated/Sanskritam`)](https://github.com/mrpirated/Sanskritam) — Community Sanskrit learning and text repository. `[Devanagari]` `[FOSS]`
* [Sanskriti (`killerpanda101/sanskriti`)](https://github.com/killerpanda101/sanskriti) — Open-source Sanskrit language and cultural reference project. `[FOSS]`
* [PEZ Sanskrit (`PEZ/Sanskrit`)](https://github.com/PEZ/Sanskrit) — Personal Sanskrit study notes, scripts, and learning exercises. `[FOSS]`
* [Halunka Sanskrit (`halunka/sanskrit`)](https://github.com/halunka/sanskrit) — Sanskrit text and linguistic utilities repository. `[FOSS]`
* [simplySanskrit (`vananasun/simplySanskrit`)](https://github.com/vananasun/simplySanskrit) — `[⚠ 404 — Needs Archive/Replacement]` Introductory Sanskrit learning repository (no longer available at original GitHub URL).

---

## 8. Complex-Script Font & Offline Setup

To ensure zero missing-glyph boxes ("tofu" `□`) when reading Devanagari (`देवनागरी`), Vedic *svara* accent marks (`U+0951–U+0952`), or Grantha/multi-script texts across desktop and mobile environments:

* **Linux (Debian / Ubuntu / Fedora):** Install Google's open-source complex-script fonts (`sudo apt install fonts-noto-core fonts-noto-extra` or `dnf install google-noto-sans-devanagari-fonts google-noto-serif-devanagari-fonts`) for full HarfBuzz conjunct shaping.
* **Android & Termux:** Android includes `Noto Sans Devanagari` system-wide; for terminal or offline CLI dictionary lookups (`indic-dict/stardict-sanskrit` with `sdcv`), use a Unicode-compliant terminal font with Devanagari fallback enabled.
* **Offline Study Stack:** Pair [Indic-Dict StarDict Sanskrit](https://github.com) (or [Desktop Sanskrit-English Dictionary](https://github.com/snskrt/desktop-dict)) with local clones of [Itihāsa](https://github.com/rahular/itihasa) or [Vālmīki Rāmāyaṇa](https://github.com/svenkatreddy/Ramayana_Book) for 100% air-gapped Sanskrit reading and lookup.





