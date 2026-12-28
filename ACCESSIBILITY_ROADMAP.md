# Technical Accessibility & Script-Preservation Roadmap (`awesome-sanskrit-fork`)

**Maintainer:** Borealis Serenity Hedling ([`@Borealiscodes`](https://github.com) • ORCID: `0009-0004-7968-5707`)  
**Upstream:** `codefordharma/awesome-sanskrit`  
**Status:** Phase 1 — Infrastructure & Audit Scaffolding  

---

## 🎯 Core Accessibility & Epistemic Goals

Curated resource lists often fail disabled readers, low-bandwidth users, and learners of non-Latin scripts by dumping long walls of bare URLs without context, format warnings, or script metadata. This fork upgrades `awesome-sanskrit` along four measurable axes:

1. **Screen-Reader Usability (`WCAG 2.2 AA/AAA`):** Eliminate bare URLs (`https://...`) so assistive technologies announce clear titles, resource types, and script formats instead of reading raw domains character by character.
2. **Script & Encoding Transparency:** Distinguish **Sanskrit** (the classical South Asian language), **Devanagari** (देवनागरी), **regional historical scripts** (Śāradā, Grantha, Bengali–Assamese, Malayalam, Telugu, Kannada), and **Latin IAST**—tagging every resource with explicit script and audio indicators (`[Devanagari]`, `[IAST]`, `[Multi-Script]`, `[Audio]`, `[Offline/FOSS]`).
3. **Zero-Tofu Font & Offline Guidance:** Provide clear instructions for installing open-source complex-script fonts (`Noto Sans Devanagari`, `Noto Serif Grantha`) so learners on Linux, Android, and constrained ARM64 devices never hit missing-glyph "tofu" boxes (`□`).
4. **Deterministic CI Link & Script Hygiene:** Automatically detect duplicate links, insecure `http://` URLs, dead domains, bare URLs, and accidental deletion of Devanagari (`U+0900–U+097F`) characters on every pull request.

---

## 🗺 Phased Technical Roadmap

### Phase 1 — Automated Audit & CI Guardrails (Current)
* [ ] **`tools/audit_links.py` (Zero-Dependency Python 3 Stdlib):** Parse `README.md` to flag:
  * Bare URLs lacking descriptive `[Anchor Text](URL)` labels.
  * Duplicate links across sections (`sanskrit.nic.in`, `gaieasanskrit.com`, `sanskrit-lexicon.uni-koeln.de`, `vedic-lang/vedic`).
  * Insecure `http://` URLs and dead/unreachable endpoints.
  * Missing Devanagari Unicode (`[\u0900-\u097F]`) preservation checks.
* [ ] **`.github/workflows/accessibility-audit.yml`:** Run `audit_links.py` on push/PR (with `fonts-noto-extra` installed so any badge or SVG rendering never collapses into `U+0936` tofu).

### Phase 2 — Structural & Screen-Reader Refactor (`README.md`)
* [ ] **Top-Level Table of Contents:** Add anchor jump links (`#dictionaries`, `#texts`, `#courses`, `#foss-tools`, `#institutes`) so keyboard and screen-reader users can bypass long lists.
* [ ] **Script & Font Setup Note:** Add a concise legend explaining `[Devanagari]`, `[IAST]`, `[Multi-Script]`, `[Audio]`, and `[FOSS]` tags alongside `Noto` font installation tips.
* [ ] **Deduplicate & Annotate Links:** Convert all ~140 bare URLs into descriptive links with one-sentence summaries and script tags.
* [ ] **Group Educational Institutes by Region:** Organize the 60+ institutes geographically (or into collapsible `<details>` blocks with clear `<summary>` labels) so mobile and screen-reader users aren't trapped in an unindexed 60-item list.

### Phase 3 — Open-Source Tools & Offline Accessibility Spotlight
* [ ] **Highlight FOSS & Local-First Tools:** Separate open-source repositories (`sanskrit_parser`, `chanda`, `sanskrit-tts`, `AI4Bharat`, `sanskrit-translit`, `stardict-sanskrit`) from proprietary web portals, noting CLI/offline availability and screen-reader compatibility.
* [ ] **Archive Dead Links via Wayback Machine:** Replace broken links (such as defunct Twitter/X handles or expired university subpages) with verified `web.archive.org` snapshots labeled `[Archived]`.

---

## 📁 Planned Fork Scaffolding

```text
awesome-sanskrit-fork/
├── .github/
│   └── workflows/
│       └── accessibility-audit.yml   # CI check for bare URLs, duplicates, dead links & Devanagari Unicode
├── tools/
│   └── audit_links.py                # Zero-dependency Python stdlib link & accessibility linter
├── ACCESSIBILITY_ROADMAP.md          # Phased accessibility & script-preservation plan
├── LICENSE                           # Upstream license preserved
└── README.md                         # Accessible, deduplicated, script-tagged Sanskrit directory
```

---

## ✅ Definition of Done (Accessibility Checklist)

* **Zero Bare URLs:** 100% of external links use descriptive `[Name](URL)` text.
* **Zero Duplicate URLs:** Every resource appears once in its primary category.
* **100% Script-Tagged:** Every dictionary, text, course, and tool lists supported scripts (`Devanagari`, `IAST`, `Grantha`, etc.) and audio/offline status.
* **Green CI Audit:** `python3 tools/audit_links.py --strict` passes with zero warnings.
