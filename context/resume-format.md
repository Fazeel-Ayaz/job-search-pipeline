# Resume Format Rules
> Loaded by: Resume Tailor only
> Do NOT load for any other agent — this is resume-generation context only

---

## Content Rules (CRITICAL — apply to every resume)

1. **No em dashes** — never use `—` anywhere in the resume or cover letter; use `:`, `;`, or commas instead
2. **Always use the correct parent company name** — verify the owning group for every company reference. Never guess or reuse a group name from a different employer.
3. **Stats from metrics reference only** — use only numbers from the Resume Metrics Reference in `context/profile.md`. Do not fabricate or round up. Work experience descriptions are intentionally high-level — never copy them verbatim into a resume bullet.

---

## Bullet Writing — XYZ Format (CRITICAL — apply to every experience bullet)

Source: [Simplify Jobs — How to use the XYZ resume format](https://simplify.jobs/blog/how-to-use-the-xyz-resume-format)

**Formula:** "Accomplished [X] as measured by [Y] by doing [Z]"
- **X (Achievement)** — start with a strong action verb describing the outcome
- **Y (Metric / Context)** — quantify with a hard number, percentage, currency, scope, or team size
- **Z (Action)** — name the specific lever, tactic, framework, or tool used

### Rules

1. **Always lead with the action verb, never with a prepositional phrase.** ("Drove [X]% [metric] by…" not "By implementing X, drove [X]% [metric]…")
2. **Past tense for prior roles, present tense for current role.** Never mix within the same bullet.
3. **Every bullet must contain a number.** If a hard metric isn't available, quantify by scope (markets, team size, budget, audience size, channels owned).
4. **Don't repeat action verbs within the same role block.** Rotate across: Owned, Built, Drove, Designed, Led, Launched, Scaled, Deployed, Orchestrated, Re-engineered, Integrated, Reduced, Improved, Increased, Co-developed.
5. **Inject JD keywords naturally into the Z (action) clause** — never bolted on as a list. If the JD says "always-on triggered programmes", write "built always-on triggered programmes via Braze" rather than "managed CRM (always-on, triggered)".
6. **No hedging.** Cut "helped", "supported", "contributed to", "assisted with", "up to X%". Own the number or state the floor.
7. **No prose intros or paragraph context inside a bullet.** Italic tagline under the role title carries the context — bullets carry the proof.
8. **No first person.** Never "I", "my", "we". Verb-first construction (Rule 1) already makes this automatic.
9. **Favor plain, skimmable sentences over stacked compound clauses.** A bullet may split into two short sentences — a bolded headline sentence (outcome + metric) followed by one plain sentence of method/context — instead of cramming outcome, metric, method, and scope into one long compound sentence. All three XYZ parts still have to be there; this changes rhythm, not content.

### Recommended Verbs by Bullet Type

| Bullet type | Verbs |
|---|---|
| Ownership / strategy | Owned, Led, Shaped, Drove, Directed |
| Build / launch | Built, Designed, Launched, Deployed, Scaled, Re-engineered |
| Analysis / insight | Analysed, Diagnosed, Identified, Modelled, Forecasted |
| Optimisation | Improved, Reduced, Increased, Optimised, Decontaminated |
| Cross-functional | Co-developed, Partnered, Orchestrated, Aligned |

### Good vs Bad Examples

| ❌ Weak | ✅ XYZ-formatted |
|---|---|
| "Worked on CRM campaigns across email and push" | "Built always-on triggered lifecycle programmes across email, push, in-app, and SMS via [tool]; drove **[X]% [metric] uplift per user** and **[Y]% CVR uplift**" |
| "Helped reduce churn through behavioural targeting" | "Built churn prediction model identifying at-risk cohorts: **[X]% churn reduction** and **[Y]% incremental revenue uplift**" |
| "Contributed to [product] membership growth" | "Drove freemium-to-premium activation for [product]: **+[X]pp conversion uplift** via cross-sell lifecycle campaigns timed to [engagement signal]" |
| "Ran A/B tests to improve cost efficiency up to [X]%" | "Designed holdout-group experimentation framework; improved cost per incremental [metric] by **[X]%**" |

**Same content as plain skimmable prose (Rule 9), full clause bolded, tag-prefixed:**
`**Lifecycle Strategy:** **Grew [metric] by [X]% across [N] markets.** Built cohort-targeted activation and retention campaigns, tailoring incentive depth to each customer's value tier.`
Two short sentences, one tag, the whole outcome+metric clause bolded — not everything stacked into one compound sentence.

### Category Tags — no brackets

Square brackets have caused parsing issues in Workday, so tags are never wrapped in `[ ]`. Write each tag as a bolded label plus colon, at the start of the bullet: `**Lifecycle Strategy:** Grew GMV per user by 7%...`

Pick only the JD's **top 2-3 most important requirements** (from JD Filter + primary archetype, not an exhaustive keyword list) and turn those into 2-3 tags for the whole role block. A tag covers multiple bullets — 2-3 bullets per tag is normal. Never invent a new tag per bullet; that reads as keyword-stuffing, not signal.

---

## Format Rules (CRITICAL)

All tailored resumes must:

1. Be **exactly 1 page** — verify with pypdf before returning
2. **Fill the full page.** The resume must use all available vertical space; do not leave visible whitespace at the bottom. After the initial draft, visually inspect the PDF. If whitespace remains, pull additional P1/P2 pointers from the Resume Metrics Reference to add bullets to existing role blocks, expand compressed earlier roles with a second bullet, or add more side project entries. Keep pulling until the content reaches the bottom margin. Every added bullet must follow the same XYZ format and single-focus tailoring rule.
3. Follow the **exact same structure** as your base resume templates in the root folder (as defined in context/profile.md and mapped to archetypes in skills/archetypes.md)
4. Use the reportlab generation workflow (write `resumes/gen_[company]_[role]_resume.py`, run it, verify)
5. **PDF spec:** A4 page, Helvetica font, margins: 0.44in top/bottom, 0.37in left, 0.30in right

---

## Resume Structure

1. **Name** — large bold, top center-left
2. **Contact line** — city | phone | email | LinkedIn (smaller, below name)
3. **Summary** — 2–3 lines, tailored to the role using primary archetype's summary angle
4. **Work Experience** — reverse chronological
   - Company | Role Title (bold) + date right-aligned
   - Italic context line(s) under the title, before bullets — up to two: (1) a one-line company/scope blurb, only when the company or its scale isn't already obvious, and (2) a one-line role-scope line (what you specifically owned). Skip whichever doesn't earn its space — the 1-page rule wins over including both (see Seniority Framing skill).
   - Bullet points using ● with a **Bold Tag:** prefix (2-3 tags total per role block, reused across bullets — see Category Tags above; no brackets, not one tag per bullet)
   - Sub-bullets numbered (1), (2), (3) for grouped items within a category
   - Bold the whole leading outcome+metric clause of each bullet, not just the bare number
5. **Side Projects** — condensed, 1–2 lines each
6. **Education** — 1 line
7. **Additional Skills** — bold category labels + tools listed after

---

## Which Base Resume to Use

Archetype detection (run first — see `skills/archetypes.md`) determines the framing. Base template controls layout:

See `skills/archetypes.md` — each archetype definition specifies which base template it maps to. Use the primary archetype's mapping. When in doubt, use whichever base template most closely fits the primary archetype's framing angle.

---

## Resume Generation Sub-Workflow (Step 4.5 — triggered after Approved? = true)

For each `Approved? = true` Notion row without a generated resume:

**a. Fetch JD** — pull the full JD from the Notion page body (user pastes JD there if the career site blocks WebFetch)

**b. Run job-application-resume skill (analysis only)** — invoke `Skill(skill: "anthropic-skills:job-application-resume")` to produce:
- **Match scorecard** (Step 2): match score /100, candidate years vs JD required years, industry fit, top 5 missing JD keywords tagged Critical/High/Medium, 3 red flags a hiring manager spots in <10 seconds
- **ATS Skip Zone audit** (Step 3): bullet-by-bullet Read/Skim/Skip classification of draft bullets, with rewrites for every Skim and Skip
- **IGNORE the skill's Step 4 PDF spec** — do NOT use the skill's default PDF layout. Its output here is analytical input only.

**c. Choose resume base** — See `skills/archetypes.md` for the mapping defined for your profile. Use the primary archetype's base template.

**d. Generate PDF** — write `resumes/gen_[company]_[role]_resume.py`. If prior generation scripts exist in `resumes/`, read the most recent `gen_*.py` as a style reference. Otherwise build from scratch using `resumes/_pdf_common.py`. Apply format rules above and feed in the ATS-audited bullets from step (b). Save to `resumes/[Your-Name]-[Company]-[RoleSlug].pdf`.

**e. Inject keywords** — every Critical and High missing keyword from step (b)'s scorecard into the resume, either in a bullet or in the Additional Skills row, never as filler.

**f. Write cover letter** — invoke `skills/cover-letter.md`. Research company before writing paragraph 3. Follow the 4-paragraph structure: opening hook (specific, never generic) → match (two strongest proof points with numbers) → company fit (researched detail) → close (specific CTA). Generate cover letter PDF: `resumes/[Your-Name]-[Company]-[RoleSlug]-Cover-Letter.pdf`. Verify 1 page.

**g. Insert into Notion** — formatted resume text + cover letter into Notion page body under `## Tailored Resume` and `## Cover Letter` headings; update `Keywords` field with the actual JD keywords used.

**h. Verify** — PDF is exactly 1 page with pypdf; every bullet starts with an action verb; every bullet contains a number or hard scope; no em dashes; all parent company names correct.
