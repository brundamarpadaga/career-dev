#!/usr/bin/env python3
"""
Regenerates the HTML dashboard (index.html, job-tracker.html, skills-roadmap.html,
profile.html) from the markdown source files (job-tracker.md, skills-roadmap.md,
profile.md) in the same folder.

Run this any time the .md files are updated:
    python3 build_pages.py

The .md files remain the source of truth / easy-to-edit source. The .html files
are the clickable, browsable output — just double-click one to open it in Chrome.
"""
import re
import datetime
import pathlib
import markdown

FOLDER = pathlib.Path(__file__).parent

STYLE = """
<style>
  :root {
    --bg: #0f1115;
    --panel: #171a21;
    --border: #262b36;
    --text: #e6e8eb;
    --muted: #9aa2b1;
    --accent: #5eb0ff;
    --accent2: #7ee3a3;
    --warn: #f2b84b;
    --skip: #6b7280;
  }
  * { box-sizing: border-box; }
  body {
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    max-width: 1100px;
    margin: 0 auto;
    padding: 32px 24px 80px;
    line-height: 1.55;
  }
  body.wide { max-width: 1360px; }
  nav {
    display: flex;
    gap: 8px;
    margin-bottom: 28px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 16px;
    flex-wrap: wrap;
  }
  nav a {
    color: var(--muted);
    text-decoration: none;
    padding: 6px 14px;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 600;
  }
  nav a.active, nav a:hover { color: var(--text); background: var(--panel); }
  h1 { font-size: 26px; margin-bottom: 4px; }
  h2 { font-size: 19px; margin-top: 36px; border-top: 1px solid var(--border); padding-top: 24px; }
  h3 { font-size: 15px; color: var(--accent); margin-top: 24px; }
  .updated { color: var(--muted); font-size: 13px; margin-bottom: 24px; }
  p { color: var(--text); }
  ul, ol { padding-left: 22px; }
  li { margin-bottom: 4px; }
  strong { color: #fff; }
  a { color: var(--accent); }
  a:hover { text-decoration: underline; }
  table { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 16px 0 28px; font-size: 13.5px; }
  th, td {
    border: 1px solid var(--border);
    padding: 8px 10px;
    text-align: left;
    vertical-align: top;
    overflow-wrap: break-word;
    word-break: break-word;
  }
  th { background: var(--panel); color: var(--muted); font-weight: 600; position: sticky; top: 0; }
  tr:nth-child(even) td { background: #12141a; }
  /* Job tracker table: Date | Role | Company | Source | Link | Platform | Status | Notes */
  table.tracker-table th:nth-child(1), table.tracker-table td:nth-child(1) { width: 7%; }
  table.tracker-table th:nth-child(2), table.tracker-table td:nth-child(2) { width: 13%; }
  table.tracker-table th:nth-child(3), table.tracker-table td:nth-child(3) { width: 11%; }
  table.tracker-table th:nth-child(4), table.tracker-table td:nth-child(4) { width: 7%; }
  table.tracker-table th:nth-child(5), table.tracker-table td:nth-child(5) { width: 6%; }
  table.tracker-table th:nth-child(6), table.tracker-table td:nth-child(6) { width: 8%; }
  table.tracker-table th:nth-child(7), table.tracker-table td:nth-child(7) { width: 9%; }
  table.tracker-table th:nth-child(8), table.tracker-table td:nth-child(8) { width: 39%; }
  /* Skills-roadmap gaps table: Date | Skill/tech gap | Seen in posting | How to close it */
  table.gaps-table th:nth-child(1), table.gaps-table td:nth-child(1) { width: 8%; }
  table.gaps-table th:nth-child(2), table.gaps-table td:nth-child(2) { width: 20%; }
  table.gaps-table th:nth-child(3), table.gaps-table td:nth-child(3) { width: 27%; }
  table.gaps-table th:nth-child(4), table.gaps-table td:nth-child(4) { width: 45%; }
  .status-good { color: var(--accent2); font-weight: 600; }
  .status-drafted { color: var(--accent); font-weight: 600; }
  .status-skip { color: var(--skip); }
  .status-review { color: var(--warn); font-weight: 600; }
  .status-blocked { color: #f28b82; font-weight: 600; }
  code { background: var(--panel); padding: 1px 5px; border-radius: 4px; font-size: 0.9em; }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px,1fr)); gap: 14px; margin: 20px 0 32px; }
  .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 18px; }
  .card h3 { margin-top: 0; }
  .card .n { font-size: 30px; font-weight: 700; color: var(--text); }
  .banner {
    background: linear-gradient(135deg, rgba(126,227,163,0.12), rgba(94,176,255,0.10));
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 24px;
    font-size: 15.5px;
  }
  .banner strong { color: var(--accent2); }
  .task-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px,1fr)); gap: 12px; margin: 16px 0 28px; }
  .task-card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; }
  .task-card.focus { border-color: var(--accent2); background: linear-gradient(135deg, rgba(126,227,163,0.09), var(--panel)); }
  .task-card .task-title { font-weight: 600; color: #fff; font-size: 14.5px; margin-bottom: 6px; }
  .task-card .task-detail { color: var(--muted); font-size: 13px; line-height: 1.5; }
  .task-card .tag {
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    padding: 2px 8px;
    border-radius: 999px;
    margin-bottom: 8px;
  }
  .tag-today { background: rgba(126,227,163,0.18); color: var(--accent2); }
  .tag-progress { background: rgba(94,176,255,0.18); color: var(--accent); }
  .tag-waiting { background: rgba(242,184,75,0.18); color: var(--warn); }
  .section-lead { color: var(--muted); font-size: 14.5px; margin: 4px 0 4px; }
</style>
"""

NAV_ITEMS = [
    ("index.html", "Overview"),
    ("job-tracker.html", "Job Tracker"),
    ("skills-roadmap.html", "Skills Roadmap"),
    ("profile.html", "Profile"),
]


def nav_html(active):
    links = []
    for href, label in NAV_ITEMS:
        cls = "active" if href == active else ""
        links.append(f'<a class="{cls}" href="{href}">{label}</a>')
    return "<nav>" + "".join(links) + "</nav>"


def linkify(text):
    """Turn bare URLs into markdown links so the markdown renderer makes them clickable,
    but skip URLs already inside markdown link/image syntax. Display text is a short
    "Open" label rather than the raw URL so long links don't force wide table columns
    or horizontal scrolling."""
    url_pattern = re.compile(r'(?<!\]\()(?<!["\'])(https?://[^\s|)\]]+)')

    def repl(m):
        url = m.group(1).rstrip('.,)')
        return f'[Open ↗]({url})'

    return url_pattern.sub(repl, text)


def status_class(status):
    s = status.lower()
    if "good match" in s or "drafted" in s:
        return "status-good" if "good" in s else "status-drafted"
    if "blocked" in s:
        return "status-blocked"
    if "review" in s or "needs review" in s:
        return "status-review"
    if "skip" in s:
        return "status-skip"
    return ""


def style_status_cells(html):
    """Post-process rendered table HTML to color-code the Status column (5th <td> in
    job-tracker rows, which follow Date|Role|Company|Source|Link|Platform|Status|Notes)."""
    def row_repl(row_match):
        row = row_match.group(0)
        cells = re.findall(r'<td>(.*?)</td>', row, flags=re.S)
        if len(cells) < 7:
            return row
        status_text = re.sub('<[^<]+?>', '', cells[6]).strip()
        cls = status_class(status_text)
        if not cls:
            return row
        # Replace the 7th <td> (index 6) with a classed version
        count = [0]

        def cell_repl(cell_match):
            count[0] += 1
            if count[0] == 7:
                return f'<td class="{cls}">{cells[6]}</td>'
            return cell_match.group(0)

        return re.sub(r'<td>.*?</td>', cell_repl, row, flags=re.S)

    return re.sub(r'<tr>.*?</tr>', row_repl, html, flags=re.S)


def strip_leading_h1(md_text):
    """Drop the first top-level '# Title' line so it doesn't duplicate the page's own <h1>."""
    lines = md_text.splitlines()
    for i, line in enumerate(lines):
        if line.strip().startswith("# "):
            del lines[i]
            break
    return "\n".join(lines)


def reverse_tables(md_text):
    """Reverse the body rows of every markdown table so the most recently added row
    (assumed to be appended at the bottom as entries are logged) shows up first.
    Header + separator rows stay in place."""
    lines = md_text.splitlines()
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        is_table_start = (
            line.strip().startswith("|")
            and i + 1 < n
            and re.match(r'^\|?\s*:?-{2,}.*\|', lines[i + 1].strip())
        )
        if is_table_start:
            header, sep = line, lines[i + 1]
            body = []
            j = i + 2
            while j < n and lines[j].strip().startswith("|"):
                body.append(lines[j])
                j += 1
            out.append(header)
            out.append(sep)
            out.extend(reversed(body))
            i = j
        else:
            out.append(line)
            i += 1
    return "\n".join(out)


def externalize_links(html):
    """Make external (http/https) links open in a new tab; internal nav links
    (job-tracker.html, etc.) are left alone so in-app navigation stays in-tab."""
    pattern = re.compile(r'<a href="(https?://[^"]+)">')
    return pattern.sub(r'<a href="\1" target="_blank" rel="noopener noreferrer">', html)


def md_to_html(md_text, table_class=None):
    md_text = strip_leading_h1(md_text)
    md_text = reverse_tables(md_text)
    md_text = linkify(md_text)
    html = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    html = style_status_cells(html)
    html = externalize_links(html)
    if table_class:
        html = html.replace("<table>", f'<table class="{table_class}">', 1)
    return html


def page(title, active, body_html, extra_head="", wide=False):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    body_class = ' class="wide"' if wide else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
{STYLE}
{extra_head}
</head>
<body{body_class}>
{nav_html(active)}
<h1>{title}</h1>
<div class="updated">Last regenerated {now}</div>
{body_html}
</body>
</html>
"""


def render_inline_md(text):
    """Render a short inline markdown snippet (bold/italic/code) to HTML without
    wrapping it in a <p> tag."""
    html = markdown.markdown(text.strip())
    if html.startswith("<p>") and html.endswith("</p>"):
        html = html[3:-4]
    return html


def parse_tasks(roadmap_md):
    """Pull the bullet list out of the '## Currently in progress (from Google
    Tasks...)' section of skills-roadmap.md and split each bullet into a
    (title, detail) pair on the first em-dash. Returns a list of dicts."""
    section_match = re.search(
        r'## Currently in progress.*?\n(.*?)(?=\n##\s)', roadmap_md, flags=re.S
    )
    if not section_match:
        return []
    section = section_match.group(1)

    lines = section.splitlines()
    in_list = False
    raw_items = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("My Tasks") or stripped.lower().startswith("my tasks"):
            in_list = True
            continue
        if in_list:
            if stripped.startswith("- "):
                raw_items.append(stripped[2:].strip())
            elif stripped == "":
                if raw_items:
                    break
            else:
                break

    tasks = []
    for item in raw_items:
        parts = re.split(r'\s+—\s+', item, maxsplit=1)
        title = parts[0].strip()
        detail = parts[1].strip() if len(parts) > 1 else ""
        low = detail.lower()
        if "today" in low:
            tag = ("Due today", "tag-today")
        elif "overdue" in low or "weeks" in low:
            tag = ("Been waiting a while", "tag-waiting")
        else:
            tag = ("In progress", "tag-progress")
        tasks.append({"title": title, "detail": detail, "tag": tag})
    return tasks


def build_tasks_section(tasks):
    if not tasks:
        return ""
    # Prefer a task due today as the suggested focus; otherwise take the first.
    focus_idx = next((i for i, t in enumerate(tasks) if t["tag"][0] == "Due today"), 0)

    cards = []
    for i, t in enumerate(tasks):
        cls = "task-card focus" if i == focus_idx else "task-card"
        tag_label, tag_cls = t["tag"]
        detail_html = render_inline_md(t["detail"]) if t["detail"] else ""
        cards.append(f"""
        <div class="{cls}">
          <span class="tag {tag_cls}">{tag_label}</span>
          <div class="task-title">{render_inline_md(t['title'])}</div>
          <div class="task-detail">{detail_html}</div>
        </div>""")

    return f"""
    <h2>On deck</h2>
    <p class="section-lead">Pulled straight from Google Tasks each run. Picking off even one of these — especially the highlighted one — counts as a good day.</p>
    <div class="task-grid">{''.join(cards)}</div>
    """


def count_recent(job_md, days=1):
    """Count postings whose 'Date found' column is within the last `days` days
    (0 = today only, 1 = today or yesterday, etc.)."""
    rows = [l for l in job_md.splitlines() if l.startswith("|") and "---" not in l]
    rows = rows[1:]  # drop header
    today = datetime.date.today()
    count = 0
    for r in rows:
        cols = [c.strip() for c in r.split("|")]
        if len(cols) < 2:
            continue
        try:
            d = datetime.datetime.strptime(cols[1], "%Y-%m-%d").date()
        except ValueError:
            continue
        if 0 <= (today - d).days <= days:
            count += 1
    return count


def count_statuses(md_text):
    rows = [l for l in md_text.splitlines() if l.startswith("|") and "---" not in l]
    rows = rows[1:]  # drop header row
    good = drafted = skip = review = blocked = total = 0
    for r in rows:
        cols = [c.strip() for c in r.split("|")]
        if len(cols) < 8:
            continue
        status = cols[7].lower()
        total += 1
        if "drafted" in status:
            drafted += 1
        elif "good match" in status:
            good += 1
        elif "blocked" in status:
            blocked += 1
        elif "review" in status:
            review += 1
        elif "skip" in status:
            skip += 1
    return dict(total=total, good=good, drafted=drafted, skip=skip, review=review, blocked=blocked)


def build_index(job_md, roadmap_md, profile_md):
    stats = count_statuses(job_md)
    new_today = count_recent(job_md, days=0)
    new_this_week = count_recent(job_md, days=6)
    tasks = parse_tasks(roadmap_md)

    momentum_bits = []
    if new_today:
        momentum_bits.append(f"<strong>{new_today} new posting{'s' if new_today != 1 else ''}</strong> found in today's run")
    elif new_this_week:
        momentum_bits.append(f"<strong>{new_this_week} new posting{'s' if new_this_week != 1 else ''}</strong> logged in the last week")
    if stats['good'] or stats['drafted']:
        momentum_bits.append(f"<strong>{stats['good'] + stats['drafted']} real matches</strong> worth your time so far")
    momentum_line = " — ".join(momentum_bits) if momentum_bits else "Fresh start — the first postings will show up here after the next run."
    banner = f"""
    <div class="banner">
      {momentum_line}. Every entry below is a posting a person actually read and judged against your real skills — that's the hard part, and it's already done.
    </div>
    """

    cards = f"""
    <div class="cards">
      <div class="card"><h3>Total postings reviewed</h3><div class="n">{stats['total']}</div></div>
      <div class="card"><h3>Strong matches</h3><div class="n">{stats['good']}</div></div>
      <div class="card"><h3>Drafted, ready for your review</h3><div class="n">{stats['drafted']}</div></div>
      <div class="card"><h3>Worth a second look</h3><div class="n">{stats['review'] + stats['blocked']}</div></div>
      <div class="card"><h3>Reviewed &amp; passed on</h3><div class="n">{stats['skip']}</div></div>
    </div>
    """

    tasks_section = build_tasks_section(tasks)

    body = banner + cards + tasks_section + """
    <h2>Get around the dashboard</h2>
    <ul>
      <li><strong><a href="job-tracker.html">Job Tracker</a></strong> — every posting found, with clickable links, source, and status.</li>
      <li><strong><a href="skills-roadmap.html">Skills Roadmap</a></strong> — real skill gaps found in postings, plus current study tasks.</li>
      <li><strong><a href="profile.html">Profile</a></strong> — skills, experience, and work-authorization notes used to triage postings.</li>
    </ul>
    <p>These pages are static snapshots regenerated from the underlying .md files each time the job-search automation runs (or whenever <code>build_pages.py</code> is re-run). Edit the .md files as the source of truth; the .html files are just for easy browsing.</p>
    """
    return page("Career Dashboard", "index.html", body)


def main():
    job_md = (FOLDER / "job-tracker.md").read_text(encoding="utf-8")
    roadmap_md = (FOLDER / "skills-roadmap.md").read_text(encoding="utf-8")
    profile_md = (FOLDER / "profile.md").read_text(encoding="utf-8")

    (FOLDER / "index.html").write_text(build_index(job_md, roadmap_md, profile_md), encoding="utf-8")
    (FOLDER / "job-tracker.html").write_text(
        page(
            "Job Tracker", "job-tracker.html",
            md_to_html(job_md, table_class="tracker-table"),
            wide=True,
        ),
        encoding="utf-8",
    )
    (FOLDER / "skills-roadmap.html").write_text(
        page("Skills Roadmap", "skills-roadmap.html", md_to_html(roadmap_md, table_class="gaps-table")),
        encoding="utf-8",
    )
    (FOLDER / "profile.html").write_text(
        page("Profile", "profile.html", md_to_html(profile_md)), encoding="utf-8"
    )
    print("Regenerated index.html, job-tracker.html, skills-roadmap.html, profile.html")


if __name__ == "__main__":
    main()
