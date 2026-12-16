# Skill: Title Triage and Coverage

**Trigger:** Any step that narrows a candidate list before JDs are read (`/job-search`, `/job-scope` batches, manual re-runs of a scan). Enforces Rule 9 (title alone is never sufficient) at scale.

A scan returns hundreds of candidates and it is not practical to read all of them. Triage is allowed, but it must be principled, recorded, and must not favour one archetype over another. In the first multi-source run, triage by title silently favoured CRM/lifecycle roles: about 155 of 405 candidates had "growth" in the title, and only about 10 were read. A second pass over the unread consumer growth roles was needed.

---

## 1. What may be dropped without reading the JD

Only these (record the reason code for each):

| Code | Reason |
|---|---|
| `EXCL-TITLE` | Title matches a hard exclusion (sales, business development, account management, media buying, SEO-only, engineering, finance, etc.) |
| `EXCL-COMPANY` | Company is excluded (`excluded_companies_by_country`, Indian-HQ) |
| `LEVEL` | Intern, trainee, apprentice, junior, or an explicitly below-range level |
| `FUNCTION` | Clearly a non-marketing/growth function (operations, IT, HR, legal, plant, clinical) |
| `DUP-TRACKER` | Already in the Notion tracker (check by company, including other roles) |
| `DUP-BATCH` | Same title and employer already in this batch |
| `DEAD` | ATS/vacancy check says closed |

## 2. What must be read

**Any title containing a target-archetype term must have its full JD read before it is dropped.** The archetype terms are the ones in `context/preferences.md` (Target Role Archetypes, Ambiguous Titles): lifecycle, CRM, retention, loyalty, membership, subscription, and growth (growth marketing, user growth, growth strategy, growth product, commercial growth, growth analytics).

A title can be dropped after reading only on JD evidence, with a reason code:

| Code | JD evidence |
|---|---|
| `PAID-CORE` | Paid media / performance marketing / user acquisition is the core of the role |
| `B2B` | B2B lead-gen, demand-gen, ABM or sales-pipeline growth with no consumer lifecycle component |
| `SALES-DISGUISED` | Account management, partnerships sales or business development under a growth title |
| `OPS-NOT-GROWTH` | Operations / PMO / process role with the word "growth" in it |
| `NO-LIFECYCLE` | No lifecycle, CRM, activation or retention component (deal-breaker per preferences) |
| `LANG-HARD` | Hard-blocking language **and** nothing else strong: otherwise log it and flag it (see `skills/eures-sourcing.md`) |
| `GEO-BLOCKED` | Role is explicitly closed to the candidate's situation (e.g. "only open to local citizens/PRs") |
| `STALE` | Posting expired or closing date passed |

## 3. Growth titles specifically

Growth is the largest and noisiest group. Do not triage it by title and do not read only the CRM-flavoured half.

1. Split growth-titled candidates into **consumer / unknown** versus **clearly B2B, paid, SEO or ops** using company, snippet and sector, not just the title.
2. Read the full JD for **every consumer/unknown** growth candidate. Use the Growth Marketing and Growth Strategy signals in `context/preferences.md` (and the GROWTH-STRAT / GROWTH-LIFECYCLE archetypes) to judge, not the CRM keyword list.
3. Drop only with a reason code from section 2.
4. Score the survivors with the normal rubric. Growth roles are scored like any other: signals may come from the lifecycle list or from the growth-strategy list.

## 4. Record and report coverage

Write `working/triage_{{DATE}}.json`: one row per candidate with `status` (`read` / `dropped-unread` / `dropped-after-read` / `logged`) and `reason`. The end-of-run summary must state:

- candidates scanned, and from which sources,
- how many were read in full, how many dropped unread (by reason code), how many dropped after reading (by reason code),
- **any archetype-term titles that were not read, and why.** The target for that list is empty.

If the list is not empty because the batch is too large, say so and offer to continue, rather than implying coverage.
