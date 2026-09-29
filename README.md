# Career Dashboard

A small static-site generator for tracking a job search. You keep three markdown
files as your source of truth — a job tracker, a skills roadmap, and a candidate
profile — and a Python script turns them into a browsable local dashboard
(`index.html` + three sub-pages) with zero backend and no dependencies beyond
the `markdown` package.

## What it does

- **`job-tracker.md`** — one row per job posting you find (date, role, company,
  source, link, status, notes). This is your log so repeat searches don't
  re-list postings you've already triaged.
- **`skills-roadmap.md`** — skill gaps you notice in postings, plus whatever
  you're currently studying to close them.
- **`profile.md`** — your contact info, target roles, work-authorization
  notes, education, experience, skills, and project list in one place, so it's
  easy to reference (or feed to an LLM) when triaging postings or drafting
  applications.
- **`build_pages.py`** — reads the three `.md` files and regenerates
  `index.html`, `job-tracker.html`, `skills-roadmap.html`, and `profile.html`.
  The index page shows summary stats (total postings, strong matches, drafted,
  needs review, skipped) and pulls "on deck" tasks out of the roadmap file.

The `.md` files are the source of truth — edit those. The `.html` files are
generated output for browsing; just double-click one to open it locally, or
serve the folder with anything (`python3 -m http.server`, GitHub Pages, etc.).

## Setting this up for yourself

1. Clone this repo.
2. Install the one dependency: `pip install markdown`.
3. Replace the contents of `profile.md` with your own info — contact details,
   target roles, work-authorization/visa status, education, experience,
   skills, and projects. Keep the section headers if you want the generated
   pages to look the same.
4. Clear out `job-tracker.md` and `skills-roadmap.md` (or leave them as
   formatting examples) and start logging your own postings/gaps using the
   same table format.
5. Drop your own resume PDF(s) into `resumes/` and update the "Resume file to
   use" note at the bottom of `profile.md`.
6. Run `python3 build_pages.py` any time you update the `.md` files, and open
   `index.html` in a browser.

Nothing here talks to a job board or LLM automatically — it's just a
lightweight way to keep your own search organized and skimmable. Plug it into
whatever search workflow (manual or AI-assisted) you're already using.

## Automating it with an AI agent

If you want an agent (with browser access) to actually run the search and
keep these files updated on a schedule, see
[`automation-agent-prompt.md`](automation-agent-prompt.md) — a template of
the recurring-task prompt this was built around, including tab hygiene,
work-authorization triage rules, and the hard "never click Submit" guardrails.
