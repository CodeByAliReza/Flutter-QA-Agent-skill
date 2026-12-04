"""Generate a simple HTML report from results.json without extra dependencies."""
import argparse
import html
import json
from pathlib import Path
from datetime import datetime

STATUSES = ["PASS", "FAIL", "BLOCKED", "SKIPPED", "NOT_EXECUTED", "INCONCLUSIVE", "NEEDS_REQUIREMENT"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="results.json")
    parser.add_argument("--output", default="report.html")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    tests = data.get("tests", [])
    counts = {s: sum(1 for t in tests if t.get("status") == s) for s in STATUSES}

    rows = []
    for test in tests:
        evidence = test.get("evidence", [])
        evidence_html = ", ".join(
            f'<a href="{html.escape(str(x), quote=True)}">{html.escape(Path(str(x)).name)}</a>'
            for x in evidence
        ) or "—"
        rows.append(
            "<tr>"
            f"<td>{html.escape(str(test.get('id', '')))}</td>"
            f"<td>{html.escape(str(test.get('category', '')))}</td>"
            f"<td>{html.escape(str(test.get('title', '')))}</td>"
            f"<td>{html.escape(str(test.get('status', 'NOT_EXECUTED')))}</td>"
            f"<td>{html.escape(str(test.get('actual') or ''))}</td>"
            f"<td>{evidence_html}</td>"
            "</tr>"
        )

    summary = " ".join(f"<li><b>{s}:</b> {counts[s]}</li>" for s in STATUSES)
    document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Flutter QA Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:32px;color:#222}} table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #ddd;padding:9px;text-align:left;vertical-align:top}} th{{background:#f2f2f2}}
li{{margin:5px 0}} .muted{{color:#666}}
</style></head><body>
<h1>Flutter Autonomous QA Report</h1>
<p class="muted">Generated: {html.escape(datetime.now().isoformat(timespec='seconds'))}</p>
<h2>Summary</h2><ul>{summary}</ul>
<p><b>Tests in input:</b> {len(tests)}. Generated tests and executed tests must be counted separately by the agent.</p>
<h2>Test results</h2>
<table><thead><tr><th>ID</th><th>Category</th><th>Test</th><th>Status</th><th>Actual result</th><th>Evidence</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<h2>Environment and limitations</h2>
<pre>{html.escape(json.dumps(data.get('environment', {}), indent=2))}</pre>
<pre>{html.escape(json.dumps(data.get('limitations', []), indent=2))}</pre>
</body></html>"""
    Path(args.output).write_text(document, encoding="utf-8")
    print(f"Report created: {Path(args.output).resolve()}")


if __name__ == "__main__":
    main()
