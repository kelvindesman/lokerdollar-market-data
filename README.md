# Remote job ads: pay, eligibility and AI mentions

![updated](https://img.shields.io/badge/updated-2026--12--28-2ea043)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22168464-1f6feb)](https://doi.org/10.5281/zenodo.22168464)
![license](https://img.shields.io/badge/license-CC--BY--4.0-blue)
![format](https://img.shields.io/badge/format-Frictionless_datapackage-8957e5)

**33.5% of the 11,472 active remote job ads we hold state pay. In August 2026, 77.2% did not say who may apply.**

This repo holds three small tables computed by [Loker Dollar](https://lokerdollar.com/en?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12) from job ads. Every row has a count, a sample size,
a date and a 95% range. The tables hold no job ads, only counts and shares.

**Last updated: 2026-12-28.** The pay table is recomputed every week. The other two are dated snapshots.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kelvindesman/lokerdollar-market-data/blob/main/examples/quickstart.ipynb)

## What the tables show

### 1. Pay: 33.5% of remote ads state it

As of 2026-12-28, 3,842 of 11,472 active remote ads state pay
(95% range 32.6–34.4%). Counted by employer, 791 of 2,421
(32.7%) state it in at least one ad. Pay we estimated ourselves is not counted.

Among the ads that state pay, by currency:

| Currency | Ads | Out of | Share | 95% range |
| --- | ---: | ---: | ---: | ---: |
| USD | 3,394 | 3,842 | 88.3% | 87.3–89.3% |
| CAD | 215 | 3,842 | 5.6% | 4.9–6.4% |
| EUR | 112 | 3,842 | 2.9% | 2.4–3.5% |
| GBP | 60 | 3,842 | 1.6% | 1.2–2% |
| SGD | 15 | 3,842 | 0.4% | 0.2–0.6% |
| AUD | 11 | 3,842 | 0.3% | 0.2–0.5% |

Currencies with fewer than 10 ads or 3 employers are left out, so the rows need not add up to 100%.
The share depends on which career pages we collect, so read it as a description of these ads, not of all hiring.

File: `pay-disclosure.csv`. Measures: `ad_states_pay`, `employer_states_pay_in_any_ad`, `currency_of_stated_pay`.

### 2. Who may apply: 77.2% of remote ads do not say

On 2026-08-19, 4,904 of 6,349 active remote ads stated no rule about where
applicants may live. Of those that did, between 59.8% and 69% shut out people outside a named region: 59.8% (864 of 1,445)
going by the ad text alone, and 69% (715 of 1,036) once feeds that only list one country are left out. If every ad
in a one-country feed is counted as restricted, the upper bound is 78.8%.

This is one snapshot and has not been refreshed. A program read the ads: when we checked it by hand,
40 of the 44 ads it marked as restricted were. Some of those ads were also used to build the program. "No rule" means it found none. It does not mean the job is open to everyone.
[Method and limits](https://lokerdollar.com/en/research/ai-hiring-stack-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12).

File: `eligibility.csv`. Measures: `states_no_eligibility_rule`, `restricted_to_a_region`.

### 3. Generative AI in job ads, five Southeast Asian markets

| Market | Ads | Out of | Share | 95% range |
| --- | ---: | ---: | ---: | ---: |
| Malaysia | 138 | 6,023 | 2.29% | 1.94–2.7% |
| Thailand | 67 | 8,522 | 0.79% | 0.62–1% |
| Singapore | 14 | 1,793 | 0.78% | 0.47–1.31% |
| Philippines | 25 | 3,357 | 0.74% | 0.5–1.1% |
| Indonesia | 51 | 23,706 | 0.22% | 0.16–0.28% |

Archived ads from 2023 to 2026, all kinds of jobs, read with one word list (ChatGPT, generative AI, LLM,
Copilot, Midjourney and similar). A mention is not a requirement. The job boards differ from market to market, so small gaps between countries may
come from the boards. [Method and limits](https://lokerdollar.com/en/research/pandoras-box-ep1-ai-job-ads-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12).

File: `generative-ai-mentions.csv`. Measures: `names_generative_ai`.

## Use it

```bash
curl -sL https://raw.githubusercontent.com/kelvindesman/lokerdollar-market-data/main/data/pay-disclosure.csv
```

```python
import pandas as pd

ai = pd.read_csv("https://raw.githubusercontent.com/kelvindesman/lokerdollar-market-data/main/data/generative-ai-mentions.csv")
print(ai[["segment", "count", "n", "share_pct", "ci95_low", "ci95_high"]])
```

```sql
-- DuckDB
SELECT segment, count, n, share_pct
FROM 'https://raw.githubusercontent.com/kelvindesman/lokerdollar-market-data/main/data/pay-disclosure.csv'
WHERE measure = 'currency_of_stated_pay'
ORDER BY count DESC;
```

[Open the notebook in Colab](https://colab.research.google.com/github/kelvindesman/lokerdollar-market-data/blob/main/examples/quickstart.ipynb) to draw all three tables ([source](examples/quickstart.ipynb)).

## Columns

All three CSV files in `data/` share these columns. Schema: [`datapackage.json`](datapackage.json) (Frictionless Data Package).

| Column | Type | Meaning |
| --- | --- | --- |
| `as_of` | date | Date the count was taken (ISO 8601). |
| `measure` | string | What is being counted. The README lists the measures under each table. |
| `segment` | string | The group the row covers: a market, a pay currency, or all remote ads. |
| `unit` | string | What count and n are counting: ads or employers. |
| `count` | integer | Number of units in the group that match the measure. |
| `n` | integer | Sample size: number of units the share is taken over. |
| `share_pct` | number | count divided by n, in percent. |
| `ci95_low` | number | Lower end of the Wilson 95% interval, in percent. |
| `ci95_high` | number | Upper end of the Wilson 95% interval, in percent. |

## Weekly counts

These rows show how many ads we hold, not how big the job market is. When we add or lose a source, they move.

Since the week before: **+1,027** active remote ads, and the share that state pay moved **+4.2 points**.

| Week of | What is counted | Active ads | State pay | Share | Employers |
| --- | --- | ---: | ---: | ---: | ---: |
| 2026-11-16 | all ads, on-site included | 18,545 | 3,559 | 19.2% | 7,296 |
| 2026-11-23 | all ads, on-site included | 21,494 | 4,125 | 19.2% | 8,403 |
| 2026-11-30 | all ads, on-site included | 22,029 | 4,326 | 19.6% | 8,557 |
| 2026-12-07 | all ads, on-site included | 20,594 | 4,498 | 21.8% | 7,909 |
| 2026-12-14 | remote ads only | 4,460 | 693 | 15.5% | 1,398 |
| 2026-12-21 | remote ads only | 10,609 | 3,052 | 28.8% | 2,411 |
| 2026-12-22 | remote ads only | 10,445 | 3,063 | 29.3% | 2,383 |
| 2026-12-28 | remote ads only | 11,472 | 3,842 | 33.5% | 2,421 |

- **14 December 2026: the count changed.** Earlier rows count every active ad in our collection, on-site jobs included. When we checked on 14 December, 16,445 of 20,982 active ads (78%) were on-site. From that date the rows count remote ads only. The two parts cannot be compared.
- **21 December 2026: we collected from more places.** During the week before, we added many employer career pages. Of the 10,415 remote ads active on 22 December, 6,276 were first collected after 14 December. The rise from 4,460 to 10,609 mostly shows wider collection. It does not show that hiring doubled.

Every week so far: [`data/stats-history.json`](data/stats-history.json). Its `counts` field says what each row counts.

## Need a finer cut?

The paid file covers Indonesia: one row per role family, province and month for six months, with ad counts,
employer counts, stated monthly pay quantiles in rupiah, remote share and the month-over-month trend. It is also aggregates only,
and cells under 10 ads or 3 employers are withheld. A commercial licence lets you resell or embed the numbers.

**[See the paid market aggregates](https://lokerdollar.com/en/data?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)**

## Cite this dataset

Attribution is the licence condition. Paste this wherever you publish a chart or a number from it:

```html
Source: <a href="https://lokerdollar.com/en/data">Loker Dollar Remote Job Market Data</a> (CC BY 4.0), retrieved 2026-12-28.
```

```bibtex
@dataset{lokerdollar_remote_job_market,
  title     = {Loker Dollar Remote Job Market Data},
  author    = {{Loker Dollar}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.22168464},
  url       = {https://lokerdollar.com/en/data},
  note      = {Version 2026-12-28. CC BY 4.0}
}
```

The DOI always resolves to the newest archived version: <https://doi.org/10.5281/zenodo.22168464>. An archived version can be older than this
page, so quote the version you used. GitHub's **Cite this repository** button reads [`CITATION.cff`](CITATION.cff).

Built something with this? [Open a showcase issue](https://github.com/kelvindesman/lokerdollar-market-data/issues/new?template=showcase.yml).

## Free reports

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
- [Cover letters on 2,999 job application forms: 85% have the box, 2.5% require it](https://lokerdollar.com/en/research/job-application-form-questions-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Remote tech jobs for juniors in 2026: 6 of 499 Cloud/DevOps and AI engineer ads say junior](https://lokerdollar.com/en/research/remote-tech-jobs-for-juniors-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [WEF's job forecasts, one year in: in share of job ads, 7 of 20 held and 5 went the other way](https://lokerdollar.com/en/research/wef-future-of-jobs-scorecard-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Job Ad Red Flags Index: hidden pay, culture wording and age caps in job ads, global and Indonesia](https://lokerdollar.com/en/research/job-ad-red-flags?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [The Great Sorting 2027: Indonesia's jobless rate fell, underemployment rose](https://lokerdollar.com/en/research/great-sorting-2027?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Indonesia IT Jobs vs Global Remote (2026)](https://lokerdollar.com/en/research/indonesia-it-jobs-vs-global-remote-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [AI-Skill Demand: Indonesia vs Global Remote (2026)](https://lokerdollar.com/en/research/ai-skill-demand-indonesia-vs-global-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Remote ≠ Remote: The Skills That Open Global Work to Indonesians (2026)](https://lokerdollar.com/en/research/remote-geo-gap-indonesia-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Who can apply? Eligibility rules in remote job ads (2026)](https://lokerdollar.com/en/research/ai-hiring-stack-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [AI in Job Ads: Indonesia vs Global (2026)](https://lokerdollar.com/en/research/ai-in-job-ads-indonesia-vs-global-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Cron vs LLM vs LangGraph vs Agent for Social Posts (2026)](https://lokerdollar.com/en/research/cron-vs-llm-vs-langgraph-vs-agent-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Pandora's Box Ep. 1: AI and Southeast Asian Job Ads (2026)](https://lokerdollar.com/en/research/pandoras-box-ep1-ai-job-ads-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [The Laptop Job Recession: Indonesia's Coders and Their Job Ads (2026)](https://lokerdollar.com/en/research/laptop-job-recession-indonesia-2026?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Future of Jobs Index, Q3 2026 (pre-baseline)](https://lokerdollar.com/en/research/future-of-jobs-2026-q3?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)
- [Future of Jobs Index: every quarterly edition](https://lokerdollar.com/en/research/future-of-jobs?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12)

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see [`LICENSE`](LICENSE). Reuse it, including commercially,
**with attribution** to [lokerdollar.com](https://lokerdollar.com/en?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=market_data_2026_12).

---

*The README, tables, notebook, schema and citation file are generated every week. Do not edit them by hand.*
