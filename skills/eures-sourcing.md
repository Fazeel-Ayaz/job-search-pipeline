# Skill: EURES Sourcing

**Trigger:** Any time EURES candidates are scanned, read, scored, or logged (source `eures` in `job_scanner.py` output, or a `europa.eu/eures` URL).

EURES is the highest-volume source of EU roles and most of its postings are written in the local language. A run that only handles English postings misses most of the real matches. In the first run that included EURES, a manual multilingual pass logged 21 qualifying roles that the English-only scan had dropped.

---

## 1. Scanning

`job_scanner.py` runs `EURES_QUERIES` (English, German, French, Dutch, Nordic, Spanish/Italian/Polish title queries), `EURES_PAGES` pages of 50 per query, over a window of at least `EURES_MIN_WINDOW_DAYS` (30). Tune these constants at the top of the EURES section; do not add EURES queries to `SEARCH_QUERIES` (those are English-only and shared with Adzuna/Reed).

**Search endpoint:** `POST https://europa.eu/eures/api/jv-searchengine/public/jv-search/search` (no key). Verified filter behaviour (checked 2026-11-08):

| Portal filter | API field | Works? | Default in scanner |
|---|---|---|---|
| Keyword in title | `keywords: [{keyword, specificSearchCode: "TITLE"}]` | Yes, fuzzy OR matching | Used |
| Keyword everywhere | `specificSearchCode: "EVERYWHERE"` | Yes, but very noisy (e.g. "CRM manager" returns 5,000+) | Not used |
| EURES flag = WITHOUT | `euresFlagCodes: ["WITHOUT"]` | Yes (excludes employers with the EURES flag) | **On** (`EURES_FLAG_CODES`) |
| Full-time | `positionScheduleCodes: ["fulltime"]` | Yes, but about 1 in 4 good postings carry no schedule | Off |
| Experience | `requiredExperienceCodes: ["between_2_and_5_years", "more_than_5_years"]` | Yes, but most postings carry no experience data (0 of 21 logged roles had it) | **Off** |
| English level | `requiredLanguages: [{"isoCode": "en", "level": "C2"}]` | Yes (the string form `en(C2)` returns HTTP 500). Returns mostly FR/BE/LU roles and almost no German ones | Off |
| Education = bachelor | `educationAndQualificationLevelCodes` | No: returns 0 for every code except "not specified" | Off |

`sortSearch` must be `BEST_MATCH` (`RELEVANCE` and `BEST_MATCH_DESC` return HTTP 500; `MOST_RECENT` is noisy). Turning on the experience or schedule filters is a recall trade-off, not a precision gain: only enable them when a run returns too much to read.

**Employer flag note:** two roles logged in the first pass (Nordic Fulfillment, Mavie) carry the EURES flag, and one of them explicitly sponsors non-EU candidates. If a run is thin, set `EURES_FLAG_CODES = []`.

## 2. Reading postings

Pull the full text from the vacancy API, never the portal page (see `agents/jd-reader.md` and `skills/ats-scanner.md`):

```
GET https://europa.eu/eures/api/jv-searchengine/public/jv/id/{id}?lang=en
```

Useful fields in `jvProfiles.{lang}`: `description`, `employer.name`, `locations[]`, `positionScheduleCodes`, `remoteWorkAllowed`, `offeredRemunerationPackage.salaries[]` (posted pay: use it in Comp Research instead of an estimate), `positionLanguages[]` (a stated language level, e.g. German C1: treat as evidence of a hard requirement), `euresFlag`, `applicationInstructions`.

**Feed truncation (check before logging).** Some feeds cut the description. The Dutch feed (`source: NL`) truncates at about 1,960 characters, ends with `...` and gives no employer URL; other postings can end mid-sentence (one French posting stopped at 4,765 characters). Rule 20 requires the complete JD, so:
- If the text ends in `...` or mid-sentence, do not log it as a full JD. Look for the employer's own posting; if there is none, report the role to the user as "found, feed truncated" and let them decide.
- The first pass held back every Dutch-feed role for this reason.

## 3. Language handling

A local-language requirement is a **flag, not an exclusion** (`context/preferences.md`: log if otherwise strong). Do not drop a posting because it is in German, French, Dutch or Swedish.

1. Read the posting in its own language and translate it yourself.
2. Judge language need from the text (`sehr gute Deutschkenntnisse`, `maîtrise du français`, `positionLanguages`, language of the ad). If fluent local language is required: Location/visa scores 5/15 (accessible but deprioritised), and the Notion Notes and JD Filter red flags say so plainly.
3. Log the **original-language text unabridged** under `## Job Description` (Rule 20). Add an `## English Summary` section **at the end** of the Notion page (after `## Comp Research`, so the strict body order is unchanged): a short English summary of duties and requirements, labelled as a summary, not a word-for-word translation.
4. Apply Posting Guard to the API text exactly as for any fetched JD.

## 4. Employers, agencies and duplicates

- Undisclosed employer, or a staffing agency posting for an unnamed client: Legitimacy = **Caution**, flag it in Notes, and prefer the employer's own posting URL if one exists.
- Staffing agencies post the same role from several branches: log once.
- Duplicate EURES entries for the same job (same title and employer, different IDs) are common; dedupe before reading.
- Check the Notion tracker for the company before logging (`Company` contains name), including other roles at the same company.

## 5. Logging

- **Job URL:** the stable portal URL `https://europa.eu/eures/portal/jv-se/jv-details/{id}?lang=en`. Put the real apply route (employer page, email, `applicationInstructions`) in Notes/Flags.
- **ATS line:** "EURES vacancy API detail returned 200 on {date} (live); published {N} days ago; source feed {XX}."
- **Deadlines:** if the posting states an application deadline, put it in Flags (one first-pass role closed on the day it was logged).
- Add each logged role to `scanned_history.json` (use `dedup_key(company, title)`) so the next scan does not resurface it.

## 6. Recall check

After changing the EURES queries or filters, re-run `scan_eures()` and confirm it still returns the roles previously logged from EURES (see `working/shortlist_eures_*.json`). The 2026-11-08 test returned 14 of 21; the misses were due to the EURES-flag filter and missing queries.
