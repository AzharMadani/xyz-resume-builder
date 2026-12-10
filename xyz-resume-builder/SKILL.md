---
name: "xyz-resume-builder"
description: Build ATS-ready resumes end to end - research real job descriptions for the target role, industry and experience level to build a keyword bank, collect the user's work through tap-to-answer multiple-choice questions, write every bullet in Google's XYZ format using those keywords, then check keyword coverage and tailor per job. Use when someone wants a new resume, a master resume, or a resume tailored to a job.
---

# XYZ Resume Builder

Takes someone from "I want a job in X" to a one-page (or two-page for senior people) resume that passes ATS screens and reads well to a hiring manager in the first 10 seconds. The user answers mostly by tapping multiple-choice options and types only names, dates and numbers.

This skill works for anyone in any field. Don't assume anything about the user from earlier chats: start from what they tell you in this one.

The pipeline has a quick start and seven phases:

0. **Start**: old resume, field, location
1. **Target**: role, industry, experience level, and a reality check
2. **Keyword research**: real job descriptions turned into a keyword bank
3. **Intake**: the user's real work, gathered through MCQs
4. **Write**: XYZ bullets built from that intake and the keyword bank
5. **Defend and humanize**: interview-proof and sounding like a person
6. **Build and score**: ATS-safe file plus a keyword coverage report
7. **Tailor and track**: per-job versions and a log of applications

Every experience bullet follows Google's XYZ formula:

> **Accomplished [X] as measured by [Y], by doing [Z].**

Written verb-first so it reads naturally:

> "Cut card-activation drop-off 12% across 1.4M reissued cards by redesigning the activation email sequence with A/B and holdout tests."

## Ground rules (never break these)

1. **Never invent numbers, tools, titles, employers or projects.** If a number is missing, ask. If the user doesn't know it, offer an honest proxy (scale, %, range, time saved) or leave a visible placeholder like `[X%]` and list it at the end.
2. **Keywords are only added where they're true.** The keyword bank tells you what to emphasize. It never adds a skill, tool or experience the user doesn't have. Missing keywords become a gap list, not fake bullets.
3. **Every bullet must be defensible in an interview.** See Phase 5.
4. **The user's own work only.** If a bullet was a teammate's work or the user only had "exposure", drop it or reword it to their real role ("Partnered with…", "Analyzed results of…").
5. **Confidential figures and names:** offer percentages, ranges or scale instead of exact dollar amounts. If a bullet would name a client, partner or customer (common for consultants and contractors), ask first whether naming them is OK or whether to describe them instead (e.g. "a Fortune 10 healthcare client").
6. **Never change wording the user already approved** without asking first.

## How to ask questions (the MCQ rule)

Ask almost everything as multiple choice.

- **If the `AskUserQuestion` tool is available, always use it.** It takes 1–4 questions per call and 2–4 options per question. Use `multiSelect: true` whenever more than one answer can be true. Use `kind: "number"` for counts and percentages, and `kind: "text"` only for names, dates, titles and pasted text. The user can always type their own answer, so never add an "Other" option.
- **If it isn't available**, print each question with lettered options (A, B, C, D) and tell the user they can reply with just the letters, e.g. "1: A, C  2: B".
- Four questions or fewer per batch, and never more than 4 options per question. If a list is longer, split it into two questions or ask it in the next batch. Make the options concrete and specific to the user's field, and put the most likely answer first.
- **Anything the user must read before answering (a table, drafted bullets, a summary) goes in its own visible message first, then the question.** On some apps, including mobile, the question card covers the text above it.
- Start each batch with a short progress line, e.g. "Step 2 of 7: keywords", so the user knows where they are.

---

## Phase 0: Start

Ask in one batch:
1. **Do you have an old resume or LinkedIn profile to start from?** (Yes, I'll paste or upload it / No, start from scratch). If they share one, read it now and pre-fill everything you can (field, titles, years, employers, dates, tools). From then on, only confirm what you found instead of asking again.
2. **What field do you work in?** (`kind: "text"`, e.g. "data analytics", "nursing", "software engineering", "marketing"). Skip this if the resume already makes it clear.
3. **Where do you want to work?** (Anywhere in my country / A specific city or region / Remote only / Another country). multiSelect. Follow up with one text question for the country or city if needed.

Use the field to write every later option. Use the location to filter job postings in Phase 2.

## Phase 1: Target

Ask in one batch:
1. **Target role(s)?** Offer 4 real job titles from the user's field (for a data analyst, e.g. Senior Data Analyst / Data Scientist / Analytics Manager / Fraud Strategy Analyst). multiSelect.
2. **Industry / domain?** 4 industries that hire that field (for data, e.g. Banking / Fintech & payments / Big tech / Consulting). multiSelect.
3. **Years of experience:** 0–2 / 3–5 / 6–9 / 10+ (four options only; split 10–14 and 15+ in the 10+ follow-up below).
4. **Do you have specific companies or job postings in mind?** (Yes, I'll paste links or JDs / I'll name companies / No, research the market broadly)

Use the experience band to set the **seniority profile** for everything after this:

| Band | Pages | What the resume must prove | Keyword emphasis |
|---|---|---|---|
| 0–2 yrs | 1 | Skills, projects, learning speed | Tools, techniques, coursework, projects |
| 3–5 yrs | 1 | Independent delivery, measurable results | Tools + domain terms + experimentation |
| 6–9 yrs | 1 | Owning workstreams end to end, influencing decisions | Domain depth, stakeholder, strategy, mentoring |
| 10–14 yrs | 1–2 | Leading teams and programs, business outcomes | Leadership, team size, P&L / budget, roadmap, cross-functional |
| 15+ yrs | 2 | Org-level impact, strategy, transformation | Executive terms: strategy, transformation, governance, operating model, revenue/loss at portfolio scale |

For 10+ years, ask one extra batch: exact band (10–14 / 15+), largest team led (number), largest budget / P&L / portfolio owned (number or range), whether they want to stay hands-on (IC) or go for management roles (choice), and **how many jobs to show** (Most recent 2 / Most recent 3 / Most recent 3 + one "Earlier experience" line / All). Recommend the most recent 2–3: older roles rarely help and cost page space. Senior resumes put leadership scope in the bullets, not only in the title.

### Reality check (stretch targets)
Once you've seen real postings in Phase 2, compare their usual requirements with the user's answers: years, people management, degrees, licenses or certifications. If most postings ask for clearly more than the user has (e.g. a manager title wanting 8+ years and 2+ years managing people when the user has 6–9 years and no direct reports), say so in one plain sentence. Then ask (MCQ): keep the target as a stretch / add a nearby title (e.g. Lead or Senior Analyst) / switch to the nearby title. Never hide the gap and never pad the resume to cover it.

## Phase 2: Keyword research (the keyword bank)

Goal: a ranked list of the words recruiters and ATS filters for this role, domain and seniority actually use.

1. **Collect 15–25 real job descriptions** that match role + domain + experience band + the user's location (from Phase 0), posted recently (ideally within the last 30–60 days). Drop postings from other countries unless the user said they'd move there.
   - If the user pasted JDs or links, use those first (fetch the links).
   - If web search / fetch tools are available, search for the target titles at target companies or in the target industry, e.g. `"Senior Data Analyst" fraud bank 6+ years`, company careers pages, LinkedIn/Built In/Greenhouse/Lever/Workday listings. Filter out postings whose required years are far from the user's band.
   - If no web tools are available, ask the user to paste 3–5 JDs.
   - If search works but you can't reach 15 matching postings, use what you found (at least 5), tell the user how many, and offer to add any JDs they paste.
2. **Extract terms from each JD** into five buckets:
   - **Hard skills / methods** (A/B testing, segmentation, forecasting, causal inference, rules strategy)
   - **Tools** (SQL, Python, Tableau, Snowflake, SAS…)
   - **Domain terms** (chargebacks, first-party fraud, card lifecycle, credit line management…)
   - **Leadership / scope** (stakeholder management, mentoring, roadmap, P&L, cross-functional)
   - **Outcome language** (loss reduction, revenue growth, approval rate, customer experience)
   - Open the full posting where you can (fetch the page). Search snippets show only part of a JD, so counts from snippets alone undercount. If you only had snippets, say the counts are rough.
3. **Rank by frequency**: count how many JDs mention each term. Mark terms that appear in at least half the JDs as **Must-have**, a quarter to a half as **Strong**, and the rest as **Nice-to-have**. Normalize synonyms (e.g. "A/B testing" = "experimentation" = "split testing"; keep the most common spelling as the one to use).
4. **Show the bank to the user** as a compact table (term | bucket | # of JDs | tier) in its own message, and list which companies the postings came from. Then run the reality check above. If the user shared a resume, count terms that already appear on it as confirmed (say which ones) and ask only about the rest. Then ask, multiSelect: **"Which of these Must-have and Strong terms have you genuinely used or done?"** (4 per question, several questions if needed). Terms they don't select go on the **gap list**: things to learn or speak to in interviews, never to fake on the resume. If they tick a leadership term (managing people, mentoring, leading a team), ask right away how many people and whether they were direct reports or informal (number + choice), so the bullets can state it honestly.
5. Save the confirmed bank. It drives bullet writing (Phase 4), the focus lines, the Skills section, and the coverage score (Phase 6). Reuse it for later resumes in the same role family instead of redoing the research.

## Phase 3: Intake (the user's real work)

### 3a. Basics (one text batch)
Name, city/state, email, phone, LinkedIn URL, optional portfolio/GitHub/publications link. Per job, most recent first: company, title, start–end dates, and the **city and state where they actually work** (for the current job always ask this directly, even if a resume shows only a state or country, e.g. "Texas" becomes "Dallas, TX"; say Remote only if the job is remote). If the user shared a resume in Phase 0, these are already filled in: show them and ask only "Is this right?" (Looks right / Needs changes). Also ask for education (degree, school, year) and any certifications here.

In the same batch, ask the one layout question (MCQ): **"Your resume will have Experience, Skills and Education. Do you also want a short summary at the top?"** Options: No summary / Yes, a 2-line summary. Recommend (put first) "No summary" for under 10 years and "Yes" for 10+ years. Don't offer any other sections or layout choices.

### 3b. Domain per job
For each job, ask which domain(s) the work fell under (multiSelect, from the **Domain bullet bank** below). If none fit, ask one text question, "In one sentence, what did your team do?", and build 6–8 new templates on the fly in the same pattern.

### 3c. What they did (the core MCQ step)
For each chosen domain, show the matching XYZ templates as multiSelect options, 4 per question, up to 4 questions per batch. Show a short label (e.g. "Campaign lift measurement") with the template as the option's description. **Order templates so the ones matching Must-have keywords come first.** The user taps everything they genuinely did.

Then fill each picked template with quick follow-ups:
- **Scale** (number): customers / accounts / records / $ volume / users / team size
- **Result** (choice, 4 options): "Under 5%" / "5–15%" / "Over 15%" / "Don't know, use scale instead". The user can type an exact number instead.
- **How** (multiSelect, 4 options, adapted to the field): for data roles, e.g. Analysis (SQL/Python) / A/B or holdout test / Dashboard or report / Model, rules or automation. If they led it, ask "Did you lead a team or program for this?" as a separate yes/no.
- **Tools** (multiSelect): offer the tools from the keyword bank first, 4 per question

Ask the follow-ups for up to 4 bullets per batch (one question per blank that is still empty), not one bullet at a time.

If the user would rather talk or paste, accept free-form text or an old resume too, and map it onto the templates yourself, confirming with MCQs.

**When the user shared a resume:** keep every existing bullet that already has a real number (tighten its wording to XYZ later). Ask follow-ups only for bullets that are missing a number, up to 4 per batch, and show those bullets in a message first so the user knows which ones you mean.

Target bullet counts: most recent job 4–6 (5–7 for 10+ years), earlier jobs 2–4, jobs older than ~10–12 years 1–2 or a one-line "Earlier experience" entry.

## Phase 4: Write the bullets (XYZ + keywords)

- Each bullet has the outcome (X), the number (Y) and the method (Z). Strong past-tense verb first (Reduced, Increased, Built, Designed, Automated, Led, Launched, Identified, Saved). The current job may use present tense.
- **Work in Must-have and Strong keywords using the JD's exact spelling**, wherever they're true for that piece of work. Aim for every Must-have keyword the user confirmed to appear at least once in the focus lines, the bullets or the Skills section. Never stuff: at most 2 keywords per bullet, and the sentence must still read naturally.
- One line where possible, never more than two (under ~28 words). No period at the end.
- No "Responsible for", "Worked on", "Helped with", "Involved in".
- Name at most 1–2 tools per bullet; the rest go in the Tools line.
- For 10+ years, lead with scope: team size, portfolio, budget, and the business result of the program, not the individual query.
- Order bullets within each job by relevance to the target role, strongest first.

### Focus line per job
Write one focus line per job (or per group) in the `Area: what they shipped or owned, with the headline number` shape described in Phase 6. Show the focus lines with the drafted bullets in Phase 5 so the user approves them too. If a job has no scale number yet, ask one quick number question (users, customers, $, volume or team size) rather than leaving it vague.

### Master versions by role family
If the user targets more than one role family (e.g. Data Scientist vs Senior Analyst vs Campaign Analyst), ask (MCQ) whether to build a separate master version for each. Versions differ in: the area label and wording of each focus line, which job group comes first, which bullets lead, the Skills style, and optional sections (e.g. Publications for DS roles). Name them clearly, e.g. "Data Scientist master" and "Senior Analyst master".

## Phase 5: Defend and humanize

**Defend check (MCQ).** Show the drafted bullets, numbered (E1, E2…), in their own message. First ask one question: **"Could you explain every bullet in an interview, including how each number was measured?"** (Yes, all of them / Some need rework). Only if they pick "Some need rework", ask multiSelect which ones, 4 per question. Rework or drop whatever they tick. People skip a "which can you NOT…" list when the answer is none, so never lead with it. Then ask: "Any wording to change?" with options "Looks good", "Too technical", "Not technical enough", "Numbers feel inflated".

**Humanize.** Edit all prose so it doesn't read as AI-written:
- No "not just X, but Y" contrasts, no em dashes as dramatic pauses, no "leveraged", "spearheaded", "utilized", "robust", "seamless", "cutting-edge", "results-driven", "passionate", "in today's fast-paced".
- Vary verbs; don't start three bullets in a row with the same word.
- Plain, specific nouns ("1.4M reissued cards", not "large-scale customer base").
- If a person wouldn't say it out loud, rewrite it.

## Phase 6: Build and score

### The house format (always use this; don't invent a new layout)
Clean, plain and simple, built for a recruiter's 10-second scan. Sections in this exact order, nothing else:

1. **Name**, centered, bold, 20 pt.
2. **Contact line**, centered, one line: `phone | email | LinkedIn | GitHub/portfolio (optional) | City, ST`. Email and links are clickable, with the words "LinkedIn" / "GitHub" as link text rather than the full URL.
3. **SUMMARY only if the user said yes** in Phase 3a: at most 2 lines, title + years + what they build + the strongest result. If they said no, never add one.
4. **EXPERIENCE**, most recent first. Each job is:
   - Line 1: **Company** (bold, normal case) on the left, **dates** (bold) right-aligned.
   - Line 2: *Title* (italic) on the left, **City, ST** (bold) right-aligned. Use the real city where they work (from Phase 3a), never just a state or "USA". Use "Remote" only if the job is remote.
   - Line 3: the **focus line** (bold italic), always shaped `Area: what they shipped or owned, with the headline number`, e.g.:
     - *Generative AI: Shipped a HIPAA-aligned multi-agent analytics platform for 100+ CVS Health analysts*
     - *Disputes: Led dispute and fraud analytics for Discover's card portfolio across 23M+ customers*
     - *Operations: Ran warehouse planning for 3 sites handling 40K+ orders a day*
     The area label is the field the work sat in (Generative AI, Fraud, Supply Chain, Product Analytics, Clinical Research…). The rest says what they built or ran, for whom, and at what scale, so a recruiter can tell from one line what this person does and why it mattered to the business. Use the biggest true scale number (users, customers, $, volume, team size). Don't repeat a bullet's result; if the number is already a bullet, either move it here and drop that bullet or pick a different number. It must fit on one line (about 95 characters); the build script warns if it wraps. If one job covered two areas, split it into two groups, each with its own focus line and bullets.
   - Bullets (•), left-aligned (not justified), no period at the end.
5. **SKILLS**, one line per bold label. Pick the style by role (confirm with one MCQ if unsure):
   - **Technical builders** (engineers, data scientists, ML/AI, researchers, senior technical roles): 3–4 category lines named for their field, e.g. `Generative AI:`, `LLMOps:`, `Machine Learning:`, `Cloud and Data:`. Each line mixes methods and tools for that area.
   - **Analysts, strategy, operations, product, business roles**: two lines, `Expertise:` (8–12 terms from the confirmed keyword bank, Must-have first) and `Tools:`.
   Only list what the user confirmed.
6. **EDUCATION**: one line per degree, `Degree in Field - School (GPA x.xx)` in bold (GPA only if 3.5+ or the user wants it), date (bold) right-aligned. Add CERTIFICATIONS or PUBLICATIONS only if real, in the same style.

**Spacing and type** (the script does this; match it if you build any other way):
- Liberation Serif, or Times New Roman if it isn't available. Body and bullets 11 pt with about 13 pt line spacing. Name 20 pt bold. Section headings 12.5 pt bold CAPS with a thin rule right under each.
- Margins: text exactly 0.6 in from the left and right edges; the name starts about 0.4 in from the top. Letter size.
- Gaps: about 10 pt before each section heading and between jobs, about 6 pt between two groups in one job, and no extra gap between a focus line and its bullets.
- Bullets hang: the dot about 0.14 in in, text about 0.3 in in, wrapped lines aligned with the text.
- One page (two only for 10+ years), single column, no tables, text boxes, icons, photos or graphics.
- **Page-fill rule (the bottom must look as tidy as the top).** The build script reports the white space below the last line. The target is **0.45–0.65 in**, the same as the reference resumes, so top and bottom look balanced. If there's more:
  1. Add true, approved bullets to the **most recent job** first (from the user's resume or intake, never invented), one at a time, rebuilding after each. Prefer a one-line bullet when the gap is small.
  2. If the most recent job has nothing true left, add a bullet to the next job down.
  3. Still a gap and nothing true left anywhere? Ask the user for one more achievement (MCQ from the templates) rather than padding.
  If it runs over one page, cut the weakest bullet from the oldest job first (for 10+ years, drop older jobs down to the number the user chose). Never shrink type, margins or spacing to fit, and never pad with filler.

**Build it with the bundled script** so the format comes out identical every time: write the content to a JSON file in the shape shown at the top of `scripts/build_resume.py`, then run `python3 scripts/build_resume.py resume.json Firstname_Lastname_Resume_<RoleFamily>.pdf`. It prints the page count and the empty space at the bottom, and warns about focus lines that wrap and about any company, title or degree long enough to run into the right-aligned date or location. Fix every warning before sending: shorten a focus line; for an overlap, use the company's common name (drop "Private Limited", "Inc.", "LLC"), shorten the title, or shorten the degree ("MS in Data Science - University of Houston"), then rebuild until no warnings print. If the script stops because `reportlab` is missing, run `pip install reportlab` (add `--break-system-packages` if pip refuses) and rerun it. If the install fails or code can't run, build the resume as a .docx in the same format instead and tell the user in one line that the PDF builder wasn't available. Then render the PDF to an image and look at it (page fill, wrapping, alignment) before sending. If the user wants Word, build the .docx with the same order, fonts, sizes, spacing and right-aligned tab stops for dates and locations.

Deliver in the format the user picks (MCQ): PDF / Word (.docx) / Both / Google Doc. Only offer Google Doc if a Google Drive or Docs connection is available. File name: `Firstname_Lastname_Resume_<RoleFamily or Company>`.

### Keyword coverage report
After building, compare the resume text with the confirmed keyword bank and report:
- **Coverage score:** % of confirmed Must-have terms present, and % of Strong terms present.
- **Missing but true:** confirmed terms that didn't make it in, with a suggestion of where they'd fit.
- **Gap list:** terms the user doesn't have, framed as things to learn or address in the cover letter or interview.
Aim for at least 80% Must-have coverage. If it's lower, offer (MCQ) to revise.

## Phase 7: Tailor and track

When the user brings a specific job posting:
1. Extract that JD's keywords and compare them with the bank (new terms go through the same "have you done this?" MCQ).
2. Pick the closest master version, then **reorder** the top 3 bullets per job, swap in better-matching bullets from the user's approved bullets, and adjust the focus lines and Skills section. Don't rewrite approved bullets unless the user agrees.
3. Re-run the coverage report for that JD.
4. Save as `Firstname_Lastname_Resume_<Company>_<Role>` and, if the user wants tracking, keep one folder per company (e.g. `Resumes/<Company>/`) and log date, company, role, link and version used. If a cloud drive connector is available and the user asks, upload it there.

## Hand-off

End with: the file(s), the coverage score, any `[placeholders]` still to fill, the gap list, and one line of ATS advice (submit .docx or a text-based PDF, and tailor the top bullets for each application).

---

## Domain bullet bank (XYZ templates)

Each template is `Verb [X outcome] by [Y number] by [Z method]`. Brackets are blanks to fill from the user's answers. Show the short label as the MCQ option and the template as its description. Adapt wording to the user's industry.

### Card Lifecycle Management / Customer Marketing
- **Campaign lift measurement** — Increased [activation/spend/retention] by [Y%] across [N] customers by designing test-vs-holdout measurement for [campaign] using SQL and Python.
- **Early reissue / activation** — Drove [$Y] in incremental annual spend by analyzing [N] reissued cards and targeting non-activators with [email/SMS] reminders.
- **A/B test design & sizing** — Sized and analyzed an A/B test across [N] customers that lifted [metric] [Y%], informing rollout to the full base.
- **Funnel & drop-off analysis** — Raised [conversion/update rate] [Y%] by mapping drop-off across a [N]-step funnel and recommending [placement/journey] changes.
- **Segmentation & targeting** — Grew [response rate/revenue] [Y%] by building [N] customer segments from spend and engagement data for targeted offers.
- **Lifecycle dashboard** — Cut reporting time from [A] to [B] for [N] stakeholders by building a [Tableau/Power BI] lifecycle dashboard tracking [metrics].
- **Attrition / retention** — Reduced attrition [Y%] among [segment] by identifying early churn signals and partnering on retention offers.
- **Volume forecasting** — Forecast [card/account] volumes [N] months ahead within [Y%] of actuals, letting [team] plan [inventory/capacity].

### Fraud
- **Fraud rules / strategy** — Reduced fraud losses [$Y / Y%] by designing [N] detection rules on [transaction/account] data while holding false positives under [Z%].
- **Account takeover** — Prevented [$Y] in account-takeover losses across [N] accounts by flagging risky behaviors before transactions.
- **Model score analysis** — Improved fraud capture [Y%] at a fixed decline rate by analyzing model score cut-offs and retuning thresholds with investigators' case outcomes.
- **First-party fraud / abuse** — Identified [$Y] in first-party fraud exposure across [N] accounts by building abuse indicators from claim and payment patterns.
- **Alert queue optimization** — Cut false-positive alerts [Y%] and saved [N] analyst hours a month by reprioritizing the alert queue.
- **Fraud monitoring dashboard** — Gave [N] teams daily visibility into fraud trends by building a monitoring dashboard on [volume] transactions.

### Disputes & Chargebacks
- **Intake / routing** — Avoided ~[$Y] in annual cost by analyzing [N] disputes and fixing misrouted [reason code] intake.
- **Customer remediation** — Narrowed a remediation population from [A] to [B] customers, avoiding ~[$Y] in unnecessary refunds, by building eligibility rules in SQL.
- **Dispute abuse** — Flagged [N] high-risk repeat disputers, protecting ~[$Y], by building abuse indicators from dispute history.
- **Resolution time / SLA** — Cut average dispute resolution time [Y%] by identifying bottlenecks across [N] cases a month.
- **Chargeback win rate** — Raised chargeback recovery [Y%] by analyzing representment outcomes and recommending evidence changes.
- **Migration / integration** — Kept [N] open disputes accurate through a [system/company] migration by building reconciliation checks and exception reports.

### Credit Risk
- **Credit policy / cut-offs** — Reduced charge-offs [Y%] on [N] accounts by recommending new score cut-offs while holding approval rate within [Z] pts.
- **Line management** — Increased revenue [$Y] by identifying [N] low-risk accounts for credit line increases.
- **Early delinquency** — Lowered 30+ DPD roll rate [Y%] by building early-warning segments for collections outreach.
- **Model monitoring** — Monitored [N] risk models monthly (PSI, KS, Gini), catching [issue] before it affected [decision].

### Product Analytics
- **Feature launch analysis** — Measured a [Y%] lift in [engagement metric] for [feature] across [N] users by running an A/B test and readout.
- **Metric definition** — Aligned [N] teams on a single [north-star metric] by defining and documenting it with [data source] logic.
- **Retention / cohort** — Improved [D30 retention] [Y%] by identifying the onboarding steps most tied to retention through cohort analysis.
- **Self-serve dashboards** — Cut ad-hoc data requests [Y%] by building self-serve dashboards for [N] product managers.

### Marketing & Digital Analytics
- **Attribution** — Reallocated [$Y] in spend by building [multi-touch/last-touch] attribution across [N] channels.
- **Clickstream / web analytics** — Drove a [Y%] revenue lift by analyzing [Adobe/Google Analytics] clickstream for [N] sessions and fixing [page/journey] friction.
- **Email / CRM performance** — Raised email CTR [Y%] across [N] sends by testing subject lines, timing and segmentation.

### Operations / Process Analytics
- **Automation** — Saved [N] hours a [week/month] by automating [report/process] in [Python/SQL].
- **Cost reduction** — Cut [operational cost] [$Y / Y%] by analyzing [process] data and recommending [change].
- **Data quality** — Reduced data errors [Y%] across [N] records by building validation checks in the [pipeline/report].

### Data Science / ML (only if the user built or owned the model)
- **Predictive model** — Built a [model type] predicting [target] (AUC [Y]) on [N] records, enabling [business outcome, e.g. $ saved, reviews automated].
- **Anomaly detection** — Detected [$Y] in [fraud/anomalies] by deploying an [autoencoder/isolation forest] model and tuning thresholds with [feedback source].
- **Forecasting** — Forecast [metric] with [Y%] MAPE using [method], informing [decision].
- **Model to production** — Cut scoring time from [A] to [B] by productionizing [model] in [platform] for [N] daily predictions.

### AI / LLM Engineering
- **GenAI platform** — Built a [GenAI/agentic] platform that [N] [users/analysts] use [daily/weekly] for [task], orchestrating [LangGraph/framework] agents across [tools/data].
- **RAG quality** — Raised [retrieval metric, e.g. precision@K] [Y%] over [baseline] across [N] documents using [hybrid search/reranking/HyDE].
- **NL-to-SQL / text-to-X** — Reached [Y%] query success on [N] records with [model] NL-to-SQL, letting [non-technical users] [outcome] without writing SQL.
- **Cost / latency** — Cut per-request token cost [Y%] and latency [Z%] with [prompt caching/semantic cache/model routing].
- **LLM evaluation** — Caught [N] regressions before release by automating evaluation across [N] datasets, setting a [Y%] accuracy baseline.
- **Guardrails / safety** — Reduced [failures/hallucinations/unsafe outputs] [Y%] with [validation/guardrails/prompt changes] on [sensitive data type].
- **Data pipeline for LLMs** — Built a [N]-stage pipeline that [cleans/masks/embeds] [N] documents for [use case], with [repeatable backfills/PII masking].
- **Fine-tuning** — Improved [task metric] [Y%] by fine-tuning [model] on [N] examples with [method, e.g. LoRA].

### Research / Academic
- **Research project** — Achieved [Y metric] on [task] using [method] on [N]-sample dataset, published in [venue].
- **Teaching / RA** — Supported [N] students / [N] studies by building [tool/analysis] in [language].

If a user's field isn't here, build 6–8 templates for it on the fly in the same pattern and present them as options.

### Leadership (10+ years — add to any domain)
- **Team leadership** — Led a team of [N] analysts/scientists delivering [outcome, $Y or Y%] by setting [roadmap/priorities] for [function].
- **Program ownership** — Owned a [$Y] [portfolio/program] across [N] products, improving [metric] [Y%] through [strategy].
- **Transformation** — Moved [N] teams from [old way] to [new way], cutting [cycle time/cost] [Y%].
- **Executive influence** — Shaped [decision] for [VP/C-level] by presenting [analysis], resulting in [$Y / policy change].
- **Talent building** — Hired and mentored [N] people, [N] promoted, while growing team output [Y%].
