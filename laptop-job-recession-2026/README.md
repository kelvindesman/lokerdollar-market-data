# The Laptop Job Recession: software's share of job ads in Indonesia, 2019 to 2026

**Averaged across three Indonesian job sites, software jobs went from 11.9% of ads in 2019–22 to 6.0% in 2024–26, a fall of about half. Over roughly the same years, the number of Indonesian GitHub accounts pushing JavaScript grew from about 21,000 a quarter to about 197,000.**

Full report, with charts and method: [English](https://lokerdollar.com/en/research/laptop-job-recession-indonesia-2026) · [Bahasa Indonesia](https://lokerdollar.com/id/research/laptop-job-recession-indonesia-2026)

![Left: Indonesian GitHub accounts pushing JavaScript, 21,000 to 197,000 a quarter. Right: software's share of ads on two job sites, falling from 17.6% to 9.9% on one](chart.png)

Published 17 November 2026, corrected 30 December 2026. This folder holds shares and counts only: no job ads and no employer names. Job sites appear under generic descriptions.

## The size of the fall depends on how you count

| How the three sites are combined | 2019–22 | 2024–26 | Fall |
| --- | ---: | ---: | ---: |
| Each site counts equally | 11.9% | 6.0% | 50% |
| Each ad counts equally | 9.2% | 5.2% | 44% |
| Sites weighted by their 2019–22 ads | 9.2% | 3.3% | 65% |

The share fell on all three sites:

| Site | 2019–22 | 2024–26 | Ads compared |
| --- | ---: | ---: | ---: |
| App-first board (data from 2021) | 14.4% | 3.5% | 28,834 |
| Professional board | 17.6% | 13.2% | 6,725 |
| Classifieds-style site (no 2024 data) | 3.8% | 1.2% | 14,560 |

`python3 recompute.py` rebuilds both tables from the CSV. It needs nothing beyond Python.

## Files

| File | What it holds |
| --- | --- |
| `laptop-job-recession-indonesia-2026.csv` | All the tables below, one value per row |
| `recompute.py` | Rebuilds the two tables above |
| `chart.png` | The chart above |

The CSV has six columns: `table`, `series`, `period`, `metric`, `value`, and `ads` (the number of ads behind the value, where we give one).

| `table` | Contents |
| --- | --- |
| `software_share_by_site` | Software-engineering share of ads, by site and year |
| `family_share_indonesia` | Share of Indonesian ads in each job family, 2019–22 and 2024–26, sites weighted by their 2019–22 ads |
| `genai_mention_by_site` | Share of ads that mention generative AI, on two sites, by year |
| `software_share_change_sea` | Change in software's share in seven Southeast Asian countries, with each country's sites weighted by their earlier ads |
| `github_language_share` | PHP, Java, TypeScript and Python as a share of GitHub accounts pushing code, by quarter: Indonesia, and the median of 95 economies |
| `forecast_2027` | Eight forecasts for December 2027, with 95% ranges and how the method did on past data |

The JavaScript account counts are not in the CSV. They come straight from GitHub's [Innovation Graph](https://github.com/github/innovationgraph).

## What this cannot tell you

- **These are shares, not numbers of jobs.** Software's share can shrink because other jobs grew.
- **A job ad is not a job.** Many jobs are filled without one, and one ad can be posted many times.
- **A GitHub account is not a working developer.**
- **The ads come from archived pages.** The Internet Archive keeps some pages and misses others, and it favours the first pages of each site.
- **Some cells are small.** The app-first board has 452 ads in 2026, and the classifieds-style site has 579 for 2024–26. Under the 65% version, that site gets 52% of the weight.
- **It does not show that AI caused the fall.** On two of the three sites the share was already falling in 2022.
- **The other countries are less certain.** The small falls could be noise, and two of the seven countries rest on a single site.

## Method in short

We read archived listing pages from Southeast Asian job sites, 2019 to 2026, and removed repeats of the same title from the same company in the same year. Claude, an AI model, sorted the job titles into 18 families. In a hand check of 200 titles from across the region, 194 were right, 4 were debatable and 2 were wrong. We leave out 2023 as the year of the break.

## Correction, 30 December 2026

The November version said Indonesia's coders had multiplied by eight. That added up GitHub's counts for each language, so one person using three languages was counted three times. It also led with a two-thirds fall, the largest of the three results above. If you cited either figure, please update it.

## Cite it

> LokerDollar data desk (2026). *The Laptop Job Recession.* LokerDollar Research. https://lokerdollar.com/en/research/laptop-job-recession-indonesia-2026

```html
Source: <a href="https://lokerdollar.com/en/research/laptop-job-recession-indonesia-2026">LokerDollar, The Laptop Job Recession</a> (CC BY 4.0)
```

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with a link to the report. The outside data behind some tables comes from GitHub's Innovation Graph (CC0) and [Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker) (CC BY 4.0).

Found a mistake? [Open an issue](https://github.com/kelvindesman/lokerdollar-market-data/issues).
