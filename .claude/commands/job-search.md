---
description: Scan all job sources, score results, and log qualifying roles to Notion. No resume generation.
allowed-tools: Read, Write, Bash, WebFetch, WebSearch, mcp__Claude_in_Chrome__navigate, mcp__Claude_in_Chrome__get_page_text, mcp__eaaf596d-8c3c-4695-93b6-6fb9915a0cdf__notion-create-pages, mcp__eaaf596d-8c3c-4695-93b6-6fb9915a0cdf__notion-update-page, mcp__eaaf596d-8c3c-4695-93b6-6fb9915a0cdf__notion-fetch
---

# /job-search

## Context
Load before starting:
- `CLAUDE.md`
- `context/preferences.md`

---

## Step 1 — Scan
Run the scanner and save output to a dated file. The scanner ALWAYS exits 0 — even if zero
candidates pass filters. Do not treat empty output as an error or failure.

```bash
python3 job_scanner.py --output "working/candidates_$(date +%Y-%m-%d).json"
```

Read the output file. If it contains `[]` (empty array):
- Print: "Scanner returned 0 candidates after pre-filtering. Check working/candidates_$(date +%Y-%m-%d).json for raw debug info."
- Stop. Do not proceed to Step 2.

If it contains candidates, continue.

## Step 1.5 — Triage (coverage rule)
Run `skills/title-triage.md` on the candidate list before spending any fetches. Drop unread only for the listed reason codes. Every title containing a target-archetype term (lifecycle, CRM, retention, loyalty, membership, subscription, **growth**) must have its full JD read before it can be dropped, and consumer/unknown growth titles are read just like CRM ones. EURES candidates in other languages are in scope (`skills/eures-sourcing.md`): read and translate them, flag a language requirement, never drop for language alone. Write `working/triage_$(date +%Y-%m-%d).json`.

## Step 2 — ATS Check (every candidate)
Run `skills/ats-scanner.md` on every URL in the candidate list.
- Dead / 404 / closed → drop immediately. No further processing for that role.
- Open or ATS unknown → keep.

## Step 3 — Legitimacy Check (ATS survivors only)
Run `skills/legitimacy-check.md` on the snippet for each surviving candidate.
- Skip verdict → drop. Do not fetch JD.
- Caution verdict → keep. Note the flag — it will go into Notion Notes.
- Proceed verdict → keep.

## Step 4 — Fetch Full JDs (legitimacy survivors only)
For each role still standing, use `agents/jd-reader.md` to fetch the full job description text.
Do not fetch JDs for roles that were dropped — wasted tokens.

## Step 5 — JD Filter (full text)
Run `skills/jd-filter.md` on each full JD.
Record for each role: signals found, red flags, confidence level (High / Medium / Low).

## Step 6 — Score
Run `skills/score-rubric.md` on each full JD.
Keep only roles scoring 60+. Cap at 15 roles, ranked descending by score.
Drop the rest — do not log them.

## Step 7 — Archetype + Comp (60+ roles only)
For each qualifying role:
1. Run `skills/archetypes.md` — detect primary and secondary archetype with signal counts.
2. Run `skills/comp-research.md` — build P25/P50/P75 market range, set negotiation anchor (P60–75) and walk-away floor (P40).

## Step 8 — Log to Notion
Run `agents/notion-logger.md` for each qualifying role.

**Properties:**
- Role Title, Company, Location
- Status = "To Apply"
- Approved? = false
- Match Score
- Job URL
- Keywords (top matching JD keywords)
- Date Found = today
- Archetypes = "[PRIMARY] (primary) + [SECONDARY] (secondary). [Framing sentence]."
- Notes = ATS result · Legitimacy verdict · Comp range · Negotiation anchor · Match rationale · Any flags

**EURES rows:** Job URL is the portal URL; log the original-language JD unabridged under `## Job Description` and append `## English Summary` at the end of the page (after `## Comp Research`). Use posted salary from the vacancy data when present. Never log a feed-truncated description as a full JD.

**Page body (strict order):**
```
## Job Description
[Full unabridged JD text — never summarise or truncate]

## JD Filter
Signals found: [list]
Red flags: [list]
Confidence: High / Medium / Low

## Score Breakdown
Total: [X]/100
Industry match: [X]/20
JD signal density: [X]/20
Experience match: [X]/15
Keyword overlap: [X]/15
Seniority signals: [X]/15
Location/visa: [X]/15

## Archetype Detection
Primary: [CODE] — [N signals]: [list]
Secondary: [CODE] — [N signals]: [list]
Framing: [one sentence]

## Comp Research
Market range: [P25] – [P75]
Negotiation anchor: [P60–75 value]
Walk-away floor: [P40 value]
Sources: [brief note]
```

No resume. No cover letter. These come after approval via /filling-in.

---

## Stop here
Print a summary table: rank, score, company, title, location. Then state triage coverage: candidates scanned by source, read in full, dropped unread (by reason code), dropped after reading (by reason code), and any archetype-term titles left unread. List EURES roles that were found but not logged (truncated feed, etc.) with the reason.
Do not run any further steps. User reviews in Notion and sets Approved? = true for roles to pursue.
