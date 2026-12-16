# Agent: Job Discovery

## Context
Read before starting:
- `CLAUDE.md` — core rules, IDs, hard exclusions, skills table
- `context/preferences.md` — target archetypes, JD signals, geography, deal-breakers, recently applied list, target companies

Do NOT load: `context/profile.md`, `context/resume-format.md`, `context/infrastructure.md`

---

## Purpose
Scan all configured job sources for roles matching the candidate's profile. Pre-filter before Claude reads anything. Return a deduplicated candidate list ready for scoring.

## Inputs
| Variable | Source |
|----------|--------|
| `{{DATE}}` | Current date YYYY-MM-DD |
| `{{MAX_RESULTS}}` | Default 30 (pre-filter), keep top 15 after scoring |
| `{{COUNTRIES}}` | Country codes from the `portals.yml` geography section |

## Steps

### Step 1 — Run job_scanner.py
```
python3 job_scanner.py --output working/candidates_{{DATE}}.json
```
This hits the configured sources: Adzuna (10 countries), Reed UK, aijobs.net, The Muse, Remotive, Jobicy, Arbeitnow, Greenhouse (per-company), Lever (per-company), JSearch (RapidAPI), Indeed Scraper (RapidAPI), and EURES (EU/EEA + CH public vacancies, no key; multilingual title queries, see `skills/eures-sourcing.md`), and the EnglishJobs network (englishjobs.de, englishjobsearch.nl/.se/.at/.ch, englishjobs.be/.fr/.fi/.dk/.no/.es/.it/.pt/.pl/.cz/.lu/.hu/.ro; no key; English-speaking roles; countries narrowed by an optional `englishjobs:` list in `portals.yml`). Pre-filtered JSON is written to `working/candidates_{{DATE}}.json` and also printed to stdout.

To skip RapidAPI sources (saves rate limit quota): add `--skip-rapidapi`
To change recency window: add `--max-age 7` (default: 14 days)

### Step 2 — Load and review results
Read `working/candidates_{{DATE}}.json`. For each result, check:
- Is the company in `excluded_companies_by_country` (Indian-headquartered)? → drop
- Does the title contain hard-exclude terms (sales, business development, account management, performance marketing, media buying)? → drop
- Is it already in `recently_applied` list in CLAUDE.md? → drop
- Is it already in `scanned_history.json`? → drop

### Step 2.5 — Triage by the Title Triage skill
Apply `skills/title-triage.md` to the surviving candidates. A title may be dropped unread only for the listed reason codes; every title containing a target-archetype term (lifecycle, CRM, retention, loyalty, membership, subscription, **growth**) goes forward to JD reading. EURES candidates in German, French, Dutch, Swedish and other languages are in scope: do not drop them for language. Write `working/triage_{{DATE}}.json` and report coverage at the end of the run.

**EnglishJobs candidates with `needs_employer_posting: true`** are aggregated listings: the board only links out through `/clickout/` redirects, which its robots.txt disallows, so their `url` is the board's results page, not the posting. Never follow a clickout link. Find the posting on the employer's own careers site or ATS (search title + company), and use that URL for the ATS check, JD read and Notion logging. If no employer posting can be found, the role is unread-blocked (report it in coverage, never drop it silently).

### Step 3 — Apply JD Filter skill
For each surviving result, apply the **JD Filter skill** (`skills/jd-filter.md`). If the snippet alone is strong enough → tentative include. If ambiguous → flag for Step 4. If clear exclude signal → drop.

### Step 4 — Fetch full JDs for ambiguous results
For each flagged result, use Claude in Chrome to navigate to the job URL and extract the full JD text. Re-apply JD Filter skill with full text. Include or drop accordingly.

### Step 5 — Output candidate list
Return a JSON array saved to `working/candidates_{{DATE}}.json`:
```json
[
  {
    "title": "...",
    "company": "...",
    "location": "...",
    "url": "...",
    "source": "adzuna|reed|muse|remotive|jobicy|arbeitnow|greenhouse|lever|eures|englishjobs",
    "snippet": "...",
    "full_jd": "...",
    "jd_signals": ["retention", "braze", "A/B testing"],
    "pre_filter_pass": true
  }
]
```

### Step 6 — Handoff
Pass `working/candidates_{{DATE}}.json` to the **Role Scorer agent**.

## Output
`working/candidates_{{DATE}}.json` — pre-filtered candidate list with JD text and signals
