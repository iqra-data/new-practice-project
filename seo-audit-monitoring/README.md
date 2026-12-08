# SEO Audit Monitoring & Performance Tracker

Import dated audit snapshots from SEO crawlers or manually collected reports, compare the latest two audits per website, and identify regressions. Python 3.10+ standard library only.

## Run

```bash
python seo-audit-monitoring/main.py seo-audit-monitoring/sample_audits.csv
python -m unittest discover -s tests -v
```

Append one CSV row per website and audit date. Required columns: website, date (ISO YYYY-MM-DD), health_score (0–100), broken_links, missing_titles, missing_descriptions (nonnegative counts), lcp_ms (milliseconds). Normalize website URLs consistently and use the same crawler settings, score definition and LCP measurement method across audits. Export or map data from tools such as Sitewalk or Screaming Frog manually; no API integration is implemented. LCP is an imported measurement, not measured by this script.

The JSON output includes historical snapshots, latest metrics, signed changes and regressions. A higher health score is favorable; lower issue counts and LCP are favorable. A first audit has no comparison. Sample data is synthetic, not actual website measurements. This AI-assisted educational project does not crawl, schedule audits, or store credentials.
