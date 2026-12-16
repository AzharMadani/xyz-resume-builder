# XYZ Resume Builder: free AI resume builder skill for Claude

**An ATS-friendly resume builder that writes every bullet in Google's XYZ format, using keywords pulled from real job descriptions.**

XYZ Resume Builder is a free, open-source [Claude](https://claude.ai) skill. It turns Claude into a resume writer that:

1. **Researches 15–25 real job postings** for your target role, industry and experience level, and builds a ranked **keyword bank** (must-have, strong, nice-to-have) the way ATS filters and recruiters see it.
2. **Interviews you with tap-to-answer multiple-choice questions**, so you type only names, dates and numbers.
3. **Writes every bullet in Google's XYZ formula**: *Accomplished [X] as measured by [Y], by doing [Z].*
4. **Builds a clean one-page PDF** (or Word file) in a recruiter-tested layout, then scores **keyword coverage** and lists your gaps.
5. **Tailors the resume to each job** you apply for and keeps a log of versions.

It never invents numbers, tools, titles or employers. Missing keywords go on a gap list instead of becoming fake bullets.

![Sample resume made with XYZ Resume Builder](examples/sample_resume.png)

*Sample output for a fictional candidate. See [`examples/sample_resume.pdf`](examples/sample_resume.pdf).*

---

## Why XYZ bullets?

Most resumes list duties: *"Responsible for reporting and dashboards."* Hiring managers skim in about 10 seconds and look for results. The XYZ format forces every line to show **what you achieved, how it was measured, and how you did it**:

> Cut card-activation drop-off 12% across 1.4M reissued cards by redesigning the activation email sequence with A/B and holdout tests

Pair that with the exact keywords from real postings and the resume reads well to both ATS software and people.

## What you get

| Feature | What it does |
|---|---|
| Job-description keyword research | Finds 15–25 recent postings, counts how often each skill, tool and domain term appears, and ranks them |
| Multiple-choice intake | Collects your real work quickly, with honest fallbacks when you don't know an exact number |
| XYZ bullet writing | Verb-first, measurable bullets using only keywords you've actually used |
| Interview-proof check | Every bullet has to be something you can defend in an interview |
| ATS-safe PDF / Word | One-page layout with right-aligned dates and locations, text-based for ATS parsing |
| Keyword coverage score | Shows which must-have keywords your resume covers and which are gaps |
| Per-job tailoring | Re-ranks bullets and keywords for each job you apply to |

Works for any field: data and analytics, software and ML, product, operations, marketing, finance, healthcare, research and more.

## Install

### Option 1: Claude app (claude.ai or desktop)
1. Download [`dist/xyz-resume-builder.skill`](dist/xyz-resume-builder.skill).
2. Upload it to Claude as a skill (you need code execution turned on in Claude for skills to run).
3. Start a chat and say: **"Build me a resume"** or **"Tailor my resume to this job: [link]"**.

### Option 2: One text file you can paste anywhere
Download [`dist/xyz-resume-builder-skill.txt`](dist/xyz-resume-builder-skill.txt), upload it to Claude, and say: *"Make this into a skill."* The file contains the full instructions and the PDF script, with setup steps at the top.

### Option 3: Claude Code
```bash
git clone https://github.com/AzharMadani/xyz-resume-builder.git
cp -r xyz-resume-builder/xyz-resume-builder ~/.claude/skills/
```

## Requirements

- **Code execution** turned on in Claude (needed for skills and for the PDF builder).
- **Web search** is optional but recommended. Without it, the skill asks you to paste 3–5 job descriptions. Paid scraping tools such as Firecrawl or Apify are **not** required.
- The PDF builder uses Python with `reportlab`. If it's missing, the skill installs it, and if that fails it builds a Word file in the same layout.

## Build a PDF yourself

You can also run the builder directly:

```bash
pip install reportlab pdfplumber
python3 xyz-resume-builder/scripts/build_resume.py examples/sample_resume.json my_resume.pdf
```

The script prints the page count and the white space left at the bottom, and warns if a focus line wraps or a long company name or degree runs into the date. The JSON format is documented at the top of [`build_resume.py`](xyz-resume-builder/scripts/build_resume.py).

## Repo layout

```
xyz-resume-builder/
├── xyz-resume-builder/          # the skill
│   ├── SKILL.md                 # instructions Claude follows
│   └── scripts/build_resume.py  # one-page PDF builder
├── dist/
│   ├── xyz-resume-builder.skill      # ready-to-upload skill package
│   └── xyz-resume-builder-skill.txt  # whole skill as one text file
└── examples/                    # fictional sample resume (JSON, PDF, PNG)
```

## FAQ

**Is it free?** Yes. It's open source under the MIT License. Use it, share it, adapt it.

**Will it make things up to match a job?** No. The rules forbid inventing numbers, tools, titles, employers or projects. If a number is missing, it asks you or leaves a visible `[placeholder]`.

**Does it beat ATS filters?** It builds a text-based, single-column resume using the terms that appear most in real postings for your role, which is what ATS keyword matching looks for. No tool can promise an interview.

**Can I use it for a career change?** Yes. The research phase shows which must-have skills you already have and which to build, and the bullets highlight transferable results.

## Used this? Tell me how it went

Star the repo or [leave quick feedback](https://github.com/AzharMadani/xyz-resume-builder/issues/new?title=Feedback%3A%20): what role you used it for, what worked and what didn't. Feedback is public, so please don't paste your resume or contact details.

## Contributing

Issues and pull requests are welcome, especially new bullet templates for other fields, layout improvements, and test cases for the PDF builder.

## Author

Built by **Azhar Madani**, Senior Data Analyst and analytics consultant.

- GitHub: [@AzharMadani](https://github.com/AzharMadani)
- Portfolio: [azharmadani.github.io](https://azharmadani.github.io)

If this helped you land interviews, a star ⭐ helps other job seekers find it.

## License

[MIT](LICENSE)

---

*Keywords: resume builder, AI resume builder, ATS resume, ATS-friendly resume, resume generator, resume writer, Claude skill, Google XYZ formula, XYZ resume bullets, job description keyword matching, resume tailoring, free resume template, one-page resume PDF.*
