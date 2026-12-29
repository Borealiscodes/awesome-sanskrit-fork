#  Accessibility Audit Analysis & Technical Uplift Plan

**Repository:** `Borealiscodes/awesome-sanskrit-fork`  
**Audit Tool:** `tools/audit_links.py` (Python 3 stdlib)  
**Baseline Date:** December 2026  

---

## 1. Empirical Baseline Analysis

Our automated CI audit scanned `README.md` across 80 unique external endpoints and identified five measurable barriers to screen-reader navigation, link hygiene, and script preservation:

* **Bare URLs (`90` instances):** Raw `https://...` strings force assistive technologies to read domain syntax character-by-character without conveying page titles or formats.
* **Duplicate Entries (`8` domains):** Repeated links across categories (including `sanskrit.nic.in`, `sanskrit-lexicon.uni-koeln.de`, and `gaieasanskrit.com`) create redundant tab stops and maintenance drift.
* **Insecure Transport (`4` links):** Unencrypted `http://` links (`samskrutam.com`, `sanskritweb.net`, and an older `sanskrit.nic.in` entry) trigger browser mixed-content or security warnings.
* **Unreachable or Bot-Blocked Endpoints (`10` total):**
  * *True `HTTP 404` (`3` links):* Older course pages (`iitk.ac.in`), a moved university language directory (`salc.uchicago.edu`), and a removed GitHub repo (`simplySanskrit`) fail to resolve.
  * *Bot/TLS Blocks (`7` links):* Major archives (`sanskritdocuments.org`, `sanskritdictionary.com`, `ncert.nic.in`, `holybooks.com`, and `fontmeme.com`) load normally in browsers but reject automated `urllib` requests (`403`, `400`, or strict SSL chains).
* **Devanagari Script Floor (`8` scalars in `U+0900–U+097F`):** Native script presence is currently limited to the top research header, leaving resource entries untagged for script and audio support.

---

## 2. Four-Phase Technical Uplift Plan

### Phase 1: Auditor Refinement (`tools/audit_links.py`)
1. **Separate Bot/TLS Blocks from Dead Links:** Classify `HTTP 403`, `HTTP 400`, and `ssl.SSLCertVerificationError` responses as `[MANUAL CHECK]` warnings rather than fatal `[DEAD]` failures so automated CI gates stay reliable.
2. **Enforce Strict Hygiene Mode:** Enable `--strict` in `.github/workflows/accessibility-audit.yml` once bare URLs, duplicates, and `http://` entries reach zero.

### Phase 2: Link Deduplication & Transport Upgrade
1. **Consolidate Repeated Domains:** Keep one canonical entry per resource and cross-reference via internal Markdown anchor links where needed.
2. **Upgrade Transport:** Switch all `http://` links to `https://` and attach a `[⚠ Verify HTTPS]` marker to legacy portals until confirmed in a browser.
3. **Mark Flagged URLs:** Tag the 3 confirmed `404` links with `[⚠ 404 — Check Archive]` and the 7 bot-blocked portals with `[⚠ Manual Check]`.

### Phase 3: Screen-Reader & Script-Parity Formatting (`WCAG 2.2 AA/AAA`)
1. **Descriptive Anchor Text:** Replace all 90 bare URLs with `[Resource Title](URL) — One-sentence summary` entries.
2. **Modality & Script Badges:** Append consistent tags—`[Devanagari]`, `[Multi-Script]`, `[IAST]`, `[Audio]`, and `[FOSS / Offline]`—so learners know script encoding and offline usability before clicking.
3. **Collapsible Structural Landmarks:** Add a top-level Table of Contents with jump links and wrap the 60+ educational institutes inside regional `<details><summary>` groups to prevent keyboard and screen-reader fatigue.

### Phase 4: Zero-Tofu & Offline Portability Guidance
1. **Complex-Script Font Note:** Document open-source font installation (`Noto Sans Devanagari`, `Noto Serif Grantha`) for Linux, Android, and ARM64 environments to prevent missing-glyph tofu boxes (`□`).
2. **FOSS Spotlight:** Group open-source parsers, transliterators, and speech tools separately from web portals with CLI/offline compatibility notes.

---

## 3. Target Success Criteria

* **Bare URLs:** `0` (down from `90`)
* **Duplicate URLs:** `0` (down from `8`)
* **Insecure `http://` Links:** `0` (down from `4`)
* **Script & Modality Coverage:** `100%` of listed resources tagged with script and access badges
* **CI Status:** `python3 tools/audit_links.py README.md --strict` passing on every commit
