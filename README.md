# Remote Jobs That Pay in USD — a free, weekly, open dataset

![Loker Dollar — open remote job market data](assets/social-preview.png)

![active roles](https://img.shields.io/badge/active_roles-10%2C609-1f6feb)
![salary disclosure](https://img.shields.io/badge/disclose_salary-28.8%25-orange)
![updated](https://img.shields.io/badge/updated-2026--12--21-2ea043)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22168464-1f6feb)](https://doi.org/10.5281/zenodo.22168464)
![license](https://img.shields.io/badge/license-CC--BY--4.0-blue)
![format](https://img.shields.io/badge/format-Frictionless_datapackage-8957e5)

**10,609 active remote roles paying in USD, from 2,411 companies — and only 28.8% of them will tell you the salary.**

That number is the reason this repo exists. Job boards show you postings; almost
none of them let you *measure* the market. This is the measurement layer: a
weekly, openly-licensed slice of a live corpus, with each posting parsed into
structured columns — required skills, a normalised pay range, remote and
timezone fit — rather than left as prose.

Every column ships with its fill rate, below. Some of the schema is aspirational
and says so.

**[⬇️ Grab the sample CSV](data/sample-remote-jobs.csv)** · **[📈 Get the full daily dataset](https://lokerdollar.com/en/data?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)** · **[📊 Read the free market reports](https://lokerdollar.com/en/reports/roles?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kelvindesman/lokerdollar-market-data/blob/main/examples/quickstart.ipynb) — run the whole analysis in your browser, nothing to install.

> **Last updated: 2026-12-21.** Regenerated weekly from the live [Loker Dollar](https://lokerdollar.com/en?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12) corpus. Free sample here; the full enriched dataset is paid.

---

## Try it in 30 seconds

```bash
curl -sL https://raw.githubusercontent.com/kelvindesman/lokerdollar-market-data/main/data/sample-remote-jobs.csv | head -3
```

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/kelvindesman/lokerdollar-market-data/main/data/sample-remote-jobs.csv")
# Which remote roles pay the most, and who is hiring for them?
print(df.sort_values("pay_max", ascending=False)[["title", "company", "pay_min", "pay_max"]].head(10))
```

```sql
-- DuckDB: no download needed
SELECT title, company, pay_min, pay_max, pay_currency
FROM 'https://raw.githubusercontent.com/kelvindesman/lokerdollar-market-data/main/data/sample-remote-jobs.csv'
WHERE pay_period = 'yearly'
ORDER BY pay_max DESC
LIMIT 10;
```

Want it worked through end to end — top payers, pay distribution, the skills
that travel with the top of the range? **[Open the notebook in
Colab](https://colab.research.google.com/github/kelvindesman/lokerdollar-market-data/blob/main/examples/quickstart.ipynb)** ([source](examples/quickstart.ipynb)).

## Preview

| title | company | remote_type | pay_min | pay_max | pay_currency | pay_period |
| --- | --- | --- | --- | --- | --- | --- |
| Senior Product Analyst, Growth | Evolve | remote-region | 120000 | 140000 | USD | yearly |
| DIFM Sales Leader- US & Canada | Castrol | remote-region | 187000 | 267000 | USD | yearly |
| Clinical Reimbursement Assistant (Contrac… | Natera | remote-region | 17 | 25 | USD | hourly |
| Business Operations Lead | Oura | remote-region | 142000 | 210000 | USD | yearly |
| Curriculum Developer | Tailscale | remote-region | 235840 | 265320 | CAD | yearly |

_50 rows in the current sample — every one active and salary-disclosing._

## Data dictionary

`Filled` is the share of rows in **this** sample that actually carry a value —
published so you can see what the enrichment does and does not deliver before
you build on it, rather than finding out in your own notebook.

| Column | Type | Filled | Meaning |
| --- | --- | ---: | --- |
| `id` | string | 100% | Stable internal job id |
| `title` | string | 100% | Job title as posted |
| `company` | string | 100% | Hiring company |
| `location` | string | 100% | Stated location text |
| `remote_type` | string | 100% | worldwide \| regional \| country-restricted \| hybrid |
| `job_type` | string | 36% | full-time \| part-time \| contract \| internship |
| `pay_min` | integer | 100% | Lower bound of the stated range |
| `pay_max` | integer | 100% | Upper bound of the stated range |
| `pay_currency` | string | 100% | ISO 4217 currency code |
| `pay_period` | string | 100% | yearly \| monthly \| hourly |
| `skills_required` | string | 98% | JSON array — must-have skills, extracted from the posting |
| `skills_bonus` | string | 0% | JSON array — nice-to-have skills. Not yet populated; see the Filled column. |
| `green_flags` | string | 0% | JSON array — positive signals (async, equity, visa support). Not yet populated; see the Filled column. |
| `red_flags` | string | 0% | JSON array — caution signals (unpaid trial, vague scope). Sparse; see the Filled column. |
| `indonesian_context` | string | 100% | JSON — Indonesia-fit notes (timezone overlap, hiring posture) |
| `posted_at` | string | 100% | ISO 8601 posting timestamp |
| `company_size_min_stated` | string | — |  |
| `company_size_max_stated` | string | — |  |
| `company_size_seen_at` | string | — |  |
| `company_hiring_activity_trend` | string | — |  |

The sample omits `source_url` (the live apply link); the paid tiers include it.
Machine-readable schema: [`datapackage.json`](datapackage.json) (Frictionless Data Package).

## Headline numbers

- **10,609** active remote USD roles tracked right now
- **3,052** (28.8%) disclose a salary range
- **2,411** distinct hiring companies

## Weekly trend

Week over week: **+6,149** active roles, salary disclosure **+13.3 pp**.

| Week of | Active roles | With salary | Disclosure rate | Companies |
| --- | ---: | ---: | ---: | ---: |
| 2026-11-02 | 11,652 | 2,090 | 17.9% | 4,493 |
| 2026-11-09 | 15,048 | 2,770 | 18.4% | 5,926 |
| 2026-11-16 | 18,545 | 3,559 | 19.2% | 7,296 |
| 2026-11-23 | 21,494 | 4,125 | 19.2% | 8,403 |
| 2026-11-30 | 22,029 | 4,326 | 19.6% | 8,557 |
| 2026-12-07 | 20,594 | 4,498 | 21.8% | 7,909 |
| 2026-12-14 | 4,460 | 693 | 15.5% | 1,398 |
| 2026-12-21 | 10,609 | 3,052 | 28.8% | 2,411 |

Full machine-readable history: [`data/stats-history.json`](data/stats-history.json).

## 🔓 Get the market aggregates

The sample is 50 rows. The paid file is different: numbers we
compute from job ads pooled across many boards, never the ads themselves.
One row per role family × province × month for six months, with ad counts,
distinct employers, stated monthly pay quantiles (IDR), remote share and a
month-over-month trend. Small cells are withheld. A commercial licence lets you
resell or embed those aggregates.

**→ [Get the market aggregates](https://lokerdollar.com/en/data?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)**

## Cite this dataset

Attribution is the licence condition — and the fastest way to help. Paste this
wherever you publish a chart or a number from it:

```html
Source: <a href="https://lokerdollar.com/en/data">Loker Dollar Remote Job Market Data</a> (CC BY 4.0), retrieved 2026-12-21.
```

```bibtex
@dataset{lokerdollar_remote_job_market,
  title     = {Loker Dollar Remote Job Market Data --- USD roles, weekly sample},
  author    = {{Loker Dollar}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.22168464},
  url       = {https://lokerdollar.com/en/data},
  note      = {Version 2026-12-21. CC BY 4.0}
}
```

The DOI above is the *concept* DOI: it always resolves to the newest archived
version. Archived snapshots: <https://doi.org/10.5281/zenodo.22168464>.

GitHub's **Cite this repository** button reads [`CITATION.cff`](CITATION.cff).

Publishing something built on this? [Open a showcase issue](https://github.com/kelvindesman/lokerdollar-market-data/issues/new?template=showcase.yml)
— good analyses get linked from the reports below, which is a real inbound link
back to your work.

## Free reports built on this data

- [Role market reports (13 families)](https://lokerdollar.com/en/reports/roles?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesia Quarterly Labor Market Report](https://lokerdollar.com/en/reports/indonesia-quarterly-market-report?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Global remote salary benchmark](https://lokerdollar.com/en/reports/global-remote-salary-benchmark?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesian Remote Work Salary & Demand Index](https://lokerdollar.com/en/reports/indonesia-remote-salary-demand-index?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesia Remote Hiring Index (monthly)](https://lokerdollar.com/en/reports/indonesia-remote-hiring-index?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesia salary benchmark](https://lokerdollar.com/en/reports/indonesia-salary-benchmark?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesia hiring report: tech vs non-tech](https://lokerdollar.com/en/reports/indonesia-tech-hiring?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Charts to cite and embed](https://lokerdollar.com/en/reports/charts?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Remote hiring data](https://lokerdollar.com/en/remote-hiring-data?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Skills employers ask for](https://lokerdollar.com/en/insights/skills?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Remote tech jobs for juniors in 2026: 6 of 499 Cloud/DevOps and AI engineer ads say junior](https://lokerdollar.com/en/research/remote-tech-jobs-for-juniors-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [WEF's job forecasts, one year in: in share of job ads, 7 of 20 held and 5 went the other way](https://lokerdollar.com/en/research/wef-future-of-jobs-scorecard-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Job Ad Red Flags Index: hidden pay, culture wording and age caps in job ads, global and Indonesia](https://lokerdollar.com/en/research/job-ad-red-flags?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [The Great Sorting 2027: Indonesia's jobless rate fell, underemployment rose](https://lokerdollar.com/en/research/great-sorting-2027?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesia IT Jobs vs Global Remote (2026)](https://lokerdollar.com/en/research/indonesia-it-jobs-vs-global-remote-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [AI-Skill Demand: Indonesia vs Global Remote (2026)](https://lokerdollar.com/en/research/ai-skill-demand-indonesia-vs-global-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Remote ≠ Remote: The Skills That Open Global Work to Indonesians (2026)](https://lokerdollar.com/en/research/remote-geo-gap-indonesia-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [The Compliance Layer of the AI Hiring Stack (2026)](https://lokerdollar.com/en/research/ai-hiring-stack-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [AI in Job Ads: Indonesia vs Global (2026)](https://lokerdollar.com/en/research/ai-in-job-ads-indonesia-vs-global-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Cron vs LLM vs LangGraph vs Agent for Social Posts (2026)](https://lokerdollar.com/en/research/cron-vs-llm-vs-langgraph-vs-agent-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Pandora's Box Ep. 1: AI and Southeast Asian Job Ads (2026)](https://lokerdollar.com/en/research/pandoras-box-ep1-ai-job-ads-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [The Laptop Job Recession: Indonesia's Coders and Their Job Ads (2026)](https://lokerdollar.com/en/research/laptop-job-recession-indonesia-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Future of Jobs Index, Q3 2026 (pre-baseline)](https://lokerdollar.com/en/research/future-of-jobs-2026-q3?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Future of Jobs Index: every quarterly edition](https://lokerdollar.com/en/research/future-of-jobs?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)

## How it's built

Postings are ingested continuously from employer sites and job feeds, normalised
into one schema, then enriched — required skills, geo fit and Indonesia-fit
notes are extracted per posting. This repo is regenerated **every week** from
the live corpus; the push refuses to run if the active-role count falls below a
sanity floor, so a broken pipeline shows up as a stale repo, never as a silently
empty dataset.

Not every schema column is enriched yet. The `Filled` column in the data
dictionary is generated from the sample itself, so it tells you what landed this
week rather than what was promised.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see [`LICENSE`](LICENSE).
Reuse, remix and resell your analysis freely, **with attribution** to
[lokerdollar.com](https://lokerdollar.com/en?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12).

---

*README, CSV, schema and citation file are regenerated automatically every week — do not edit by hand.*
