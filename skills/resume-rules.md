# Skill: Resume Rules

**Always active.** Apply to every resume and cover letter generated in this pipeline. These rules are non-negotiable and override any default formatting behaviour.

---

## Step 0: Archetype Detection (runs before everything else)

Before keyword analysis, before writing a single bullet, before choosing a base template:
1. Load `skills/archetypes.md`
2. Run the detection workflow against the JD
3. Output the archetype call (primary + secondary + framing sentence)
4. Apply the archetype's summary angle, lead experience order, and bracket tags
5. Then proceed to keyword injection (Step 1 below)

The archetype system overrides the binary base template selection below. Use the primary archetype's framing to set which experience leads — the base template just controls layout.

---

## Content Rules

1. **No em dashes.** Never use `—` anywhere. Use `:`, `;`, or a comma instead.
2. **Verify parent company names.** Before writing any company reference, confirm the exact owning group. Never guess or reuse a group name from a different employer. Always use the legally correct name.
3. **Stats from profile only.** Use only metrics from `context/profile.md` Resume Metrics Reference. Never fabricate, estimate, or round up numbers.
4. **Exactly 1 page.** Verify with pypdf before considering the resume complete. If > 1 page, cut content — never adjust margins or font size below spec.

---

## Plain Language Rule

**Write in plain, coherent sentences — no internal jargon.** Translate every internal-only acronym, codename, or proprietary term from `context/profile.md` into what it actually is, in plain language, every time it appears:
- "[internal programme acronym]" → "a vendor co-funded incentive programme"
- "[internal benchmark codename]" → "a performance-marketing benchmark I built"
- "[internal metric shorthand]" → "an attribution model separating new customers from cross-category trial"
- Same treatment for any other internal tool, system or strategy shorthand

**Reserve exact-phrase mirroring for genuine external terms only** — JD language or industry-standard terms like "A/B testing", "churn", "freemium-to-premium". Those are the terms ATS and hiring managers actually recognize; internal codenames never did that job, they were just carried over verbatim from the master pointer text.

**The bullet must still read as one coherent sentence** a reader outside the company can follow on first pass, not a string of clauses stitched together to cram in X/Y/Z. If translating the jargon makes a bullet feel like a run-on, tighten the sentence structure, don't just append more clauses. This rule governs how the words inside the XYZ shape read; it does not change the XYZ formula itself (outcome → metric → method stays mandatory).

---

## ATS Parsability Rules

These ensure the resume is readable by every major ATS (Greenhouse, Lever, Workday, Ashby, Rippling):

1. **Single-column layout only.** No tables, text boxes, columns, or multi-panel layouts. ATS parsers read left-to-right, top-to-bottom linearly — anything else scrambles the output.
2. **No graphics, icons, charts, or unusual symbols.** Standard bullet characters (●) are fine. Decorative dividers, profile photos, rating bars, or skill meters are not.
3. **Standard section headings only.** Use: Summary, Professional Experience, Side Projects, Education, Additional Skills. Do not invent unconventional headings.
4. **Fonts and encoding.** Helvetica only (in PDF generation). No ligatures or special Unicode characters that may not survive ATS parsing.
5. **No headers or footers** containing critical information — ATS systems often skip them entirely.

---

## Keyword Integration Rules

1. **Analyse the JD for core hard skills, tools, and methodologies** before writing a single bullet. Build a keyword list: required tools (Braze, Amplitude, SQL), methodologies (A/B testing, incrementality, cohort analysis), and role-specific language (lifecycle stages, channel names).
2. **Inject keywords naturally into the Z clause** of each XYZ bullet — never bolted on at the end, never in a keyword dump. If the JD says "always-on triggered programmes", write "built always-on triggered programmes via Braze" not "managed CRM (always-on, triggered, Braze)".
3. **Mirror the JD's exact phrasing where possible.** If the JD says "retention marketing" not "user retention", use "retention marketing". ATS keyword matching is often exact-string, not semantic.
4. **Every Critical and High missing keyword** from the ATS audit (Resume Tailor agent Step 1) must appear somewhere in the resume — either in a bullet or in the Additional Skills row. Medium keywords: inject if it fits naturally, skip if it doesn't.
5. **The Summary must contain the role's 2-3 most important keywords** in the first sentence. ATS systems weight the top of the document more heavily.

---

## XYZ Bullet Format (apply to every experience bullet)

**Formula:** "Accomplished [X] as measured by [Y] by doing [Z]"

The critical rule: **lead with the result, not the action.** The outcome (X) comes first. The metric (Y) proves it. The tool/tactic/method (Z) explains how — and this is where JD keywords are injected naturally.

| Part | What it is | Example |
|------|-----------|---------|
| **X** — Outcome | Strong action verb + what changed | "Reduced Customer Acquisition Cost" |
| **Y** — Measure | Hard number, %, currency, scope, team size | "by 25% across [N] markets" |
| **Z** — Method | Specific lever, tool, framework, tactic | "by restructuring Braze campaign logic and deploying holdout-group experimentation" |

**The order matters. Wrong order = incomplete sentence that fails ATS and reads weak:**

| ❌ Wrong order (action first) | ✅ Correct order (outcome first) |
|------------------------------|----------------------------------|
| "Managed a $50k monthly ad budget on Meta and Google Ads, which resulted in a 25% reduction in CAC over six months." | "Reduced Customer Acquisition Cost by 25% across regional paid channels by restructuring Meta and Google Ads campaign architecture and deploying automated bidding strategies." |
| "Worked on the company blog and improved organic search rankings." | "Boosted organic traffic by 40% within 4 months by executing a technical SEO audit and deploying a programmatic internal linking framework." |
| "Ran A/B tests to improve cost efficiency up to 20%." | "Improved cost per incremental GMV by 20% by designing a holdout-group experimentation framework for incentive architecture — reducing contamination 4x." |

**Completeness rule — a bullet is only finished when it has all three parts:**
- Missing Z = incomplete ("Reduced churn by 7%" — how? what did you do?)
- Missing Y = vague ("Built a churn model that reduced churn" — by how much?)
- Missing X or wrong order = weak ("Managed lifecycle campaigns via Braze" — so what happened?)

**Rules:**
1. **Lead with the outcome verb.** Never start with "By doing X…", "Responsible for…", "Worked on…", "Helped with…"
2. **Past tense for prior roles, present tense for current role.** Never mix within a role block.
3. **Every bullet must have a number.** If no hard metric exists: quantify scope (N markets, N verticals, N users, N events, N properties, $Xk budget).
4. **Never repeat action verbs within the same role block.** Rotate: Reduced, Drove, Built, Designed, Led, Launched, Scaled, Deployed, Orchestrated, Re-engineered, Integrated, Improved, Increased, Co-developed, Analysed, Forecasted, Partnered, Owned.
5. **Inject JD keywords naturally into the Z clause** — never bolted on at the end as a list. If the JD says "always-on triggered programmes", write "by building always-on triggered programmes via Braze" not "managed CRM (always-on, triggered, Braze)".
6. **No hedging.** Cut "helped", "supported", "contributed to", "assisted with", "up to X%". Own the number or own the floor.
7. **No prose intros inside bullets.** Context belongs in the italic tagline under the role title — bullets carry only proof.
8. **No first person.** Never "I", "my", "we". Verb-first construction (Rule 1) already makes this automatic — if a bullet needs "I" to make sense, it's phrased wrong.
9. **Favor plain, skimmable sentences over stacked compound clauses.** A bullet may split into two short sentences — a bolded headline sentence (outcome + metric) followed by one plain sentence of method/context — rather than cramming outcome, metric, method, and scope into one long compound sentence. Read it back: if it sounds like something you'd say out loud, keep it; if it reads like a keyword list wearing sentence punctuation, simplify it. This changes rhythm, not the XYZ content requirement — all three parts (X, Y, Z) still have to be there.

**Good vs bad examples:**

| ❌ Weak / incomplete | ✅ XYZ — outcome first, all three parts |
|---|---|
| "Worked on CRM campaigns across email and push" | "Drove **[X]% GMV uplift per user** and **[Y]% CVR uplift** across [N] markets by building always-on triggered lifecycle programmes via [tool] (Email, Push, In-App, SMS)" |
| "Helped reduce churn through behavioural targeting" | "Reduced churn by **[X]%** and grew incremental revenue by **[Y]%** by building a behavioural churn prediction model to identify at-risk cohorts and deploy precision-timed win-back campaigns" |
| "Contributed to [product] growth" | "Increased freemium-to-premium conversion by **[X]pp** for [product] by designing cross-sell lifecycle campaigns timed to peak engagement moments" |
| "Ran A/B tests to improve cost efficiency" | "Improved cost per incremental [metric] by **[X]%** by designing a holdout-group experimentation framework, reducing audience contamination [N]x vs prior approach" |
| "Liaised with data team on experimentation frameworks" | "Increased [outcome] efficiency by **[X]%** by building a behavioural prediction model targeting lapsed-user cohorts with precision-timed incentive offers" |

**Same content, written as plain skimmable prose (Rule 9) with the full clause bolded and a category tag prefix:**
`**Lifecycle Strategy:** **Grew [metric] by [X]% across [N] markets.** Built cohort-targeted activation and retention campaigns, tailoring incentive depth to each customer's value tier.`
Two short sentences, one tag, full outcome+metric clause bolded — not a single compound sentence stacking every clause together.

**Category tags — no brackets:**
Square brackets have caused parsing issues in Workday, so tags are no longer wrapped in `[ ]`. Write each tag as a bolded label followed by a colon, at the start of the bullet: `**Lifecycle Strategy:** Grew GMV per user by 7%...`

Tags are no longer one-per-bullet either. Before writing bullets, identify the JD's **top 2-3 most important requirements** — the highest-priority signals from JD Filter plus the primary archetype, not an exhaustive keyword list — and turn those into 2-3 tag labels in the role's own language where possible. A single tag should cover multiple bullets (2-3 bullets per tag is normal): every bullet in a role block falls under one of the chosen 2-3 tags, reused across the block. Never invent a new tag for every bullet — that reads as keyword-stuffing, not signal.

Example for a role block: `**Lifecycle Strategy:** Grew [metric] by [X]%...` / `**Lifecycle Strategy:** Reduced churn by [Y]%...` / `**Commercial Growth:** Captured [amount] in quarterly revenue...` — two tags, not five, each covering the bullets that genuinely fit it.

---

## Structure

Use standard, unambiguous headings in this exact order:

1. **Name** — large bold, top center-left
2. **Contact line** — [FROM_PROFILE: personal.location] | {{YOUR_PHONE}} | {{YOUR_EMAIL}} | {{YOUR_LINKEDIN_URL}} | {{YOUR_GITHUB_URL}}
3. **Summary** — 2–3 lines, tailored to the role. Must contain the top 2-3 JD keywords in the first sentence. Mirror the JD's own language and framing — no generic openers ("results-driven marketer", "passionate professional").
4. **Professional Experience** — reverse chronological
   - Company | Role Title (bold) + date right-aligned
   - Italic context line(s) under the title, before bullets — up to two: (1) a one-line company/scope blurb, only when the company or its scale isn't already obvious or self-explanatory, and (2) a one-line role-scope line (what you specifically owned within it). Skip whichever line doesn't earn its space — the 1-page limit (Rule 6) wins over including both every time.
   - Bullet points using ● with a **Bold Tag:** prefix (2-3 tags total per role block, reused across bullets — see Category Tags below; no brackets, not one tag per bullet)
   - Sub-bullets numbered (1), (2), (3) for grouped items within a category
   - Bold the whole leading outcome+metric clause of each bullet (through the first comma or metric), not just the bare number — this is the skimmable headline; the rest of the sentence carries method/context in plain text
5. **Side Projects** — condensed, 1–2 lines each
6. **Education** — 1 line
7. **Additional Skills** — bold category labels + tools listed after (inject any remaining Critical/High keywords here)

---

## Base Template Selection
The archetype (Step 0 above) governs what leads and how experience is framed. Base template controls layout only. See `skills/archetypes.md` — each archetype definition specifies which base template it maps to. When in doubt, use whichever template best reflects the primary archetype's framing.

---

## Cover Letter PDF

Every resume generation script must also produce a cover letter PDF in the same `resumes/` folder:
- Filename: `{{FIRSTNAME}}-{{LASTNAME}}-{Company}-{RoleSlug}-Cover-Letter.pdf`
- Format: A4, same margins (LM=RM=0.44in, TM=0.37in, BM=0.30in), Helvetica
- Header: Name (17pt bold) + contact line (8.5pt grey) + horizontal rule
- Date line: "June 2026" (or current month/year), left-aligned, 8.5pt grey
- Body: paragraphs at 8.5pt, 12pt leading, justified, with 6pt space between paragraphs
- Closing: "Best regards," followed by name on next line
- Verify exactly 1 page with pypdf (trim to fit if needed)
- Generate both PDFs in the same script run — never one without the other

## Pre-submission Checklist
- [ ] Archetype detected and stated (primary + secondary + framing sentence)
- [ ] Summary angle matches primary archetype
- [ ] Lead bullets match primary archetype's "lead experience" list
- [ ] No internal-only jargon/acronyms/codenames left untranslated (see Plain Language Rule); every bullet reads as plain, skimmable prose a reader outside the company can follow (one or two short sentences, not a compound clause)
- [ ] No `—` anywhere
- [ ] No first person ("I", "my", "we") anywhere in Experience bullets
- [ ] Parent company names verified (not guessed)
- [ ] Single-column layout, no tables or graphics
- [ ] Standard section headings only
- [ ] Every bullet starts with a capital action verb
- [ ] Every bullet has a number or hard scope qualifier
- [ ] No repeated action verbs within a single role block
- [ ] JD keywords injected naturally (not as a dump)
- [ ] All Critical and High missing keywords from ATS audit are present
- [ ] Summary contains top 2-3 JD keywords in sentence 1
- [ ] Only 2-3 category tags used per role block, each written as `**Tag:**` (no `[ ]` brackets), each covering multiple bullets — not one tag per bullet
- [ ] Leading outcome+metric clause of each bullet is bolded as a whole, not just the bare number
- [ ] PDF is exactly 1 page (pypdf verified)
- [ ] Summary is tailored to THIS role, not generic
- [ ] Archetype logged to Notion Notes field: `Archetypes: [PRIMARY] (primary) + [SECONDARY] (secondary). [Framing sentence].`
