# Which skills come with Python in remote job ads (December 2026)

**In 1,094 active remote job ads that list Python, the skills other than soft skills listed next to it most often are AWS (34%), SQL (34%), Kubernetes (20%) and LLM work (20%). Most of those ads come from company career pages added this month; without them SQL leads at 24%.**

As of 2026-12-22. Counts from job ads collected by [Loker Dollar](https://lokerdollar.com/en?utm_source=github_data_teaser&utm_medium=referral&utm_campaign=python_skills_2026_12). There are no job ads in this folder, only counts.

![Skills listed with Python in 1,094 remote job ads](python-coskills.svg)

## 1. What employers list next to Python

Of the 1,155 active ads that list Python as a skill, 1,094 are remote: not office-based or hybrid, though some still limit where applicants may live. The skills (other than soft skills) those remote ads list most often next to Python:

| Skill | Remote ads listing it with Python | Share of the 1,094 |
| --- | ---: | ---: |
| AWS | 372 | 34% |
| SQL | 370 | 34% |
| Kubernetes | 224 | 20% |
| LLM | 220 | 20% |
| CI/CD | 201 | 18% |
| TypeScript | 185 | 17% |
| Machine learning | 182 | 17% |
| GCP | 171 | 16% |
| Azure | 161 | 15% |
| Java | 142 | 13% |
| Terraform | 129 | 12% |
| JavaScript | 124 | 11% |

So remote ads that ask for Python often also ask for a cloud platform (AWS, GCP or Azure), SQL, or Kubernetes and CI/CD. Every skill other than soft skills that is listed in at least 30 remote Python ads is in `skills-listed-with-python.csv`.

One caution on these counts. In the week before 2026-12-22 we added a large batch of company career pages, and 686 of the 1,094 remote Python ads come from it. Without that batch the order changes: of the other 408 remote Python ads, 24% list SQL, 22% TypeScript (17% across all 1,094), 21% AWS, 13% LLM and 13% Kubernetes. Shares may shift as the batch settles in.

## 2. LLM's share of skill mentions rose; we cannot yet say why

![LLM per 1,000 skill mentions](llm-weekly-share.svg)

Each week we count every skill named in the active ads. Before late October, "LLM" was 0.8 to 1.3 of every 1,000 skill mentions in our snapshots; from mid-November to mid-December it was 2.4 to 4.0. Counted together with "generative AI", "GenAI", "RAG" and "prompt engineering", the group went from 1.1 to 2.1 per 1,000 to 2.4 to 4.1: about double. It eased in the two latest full weeks (3.6, then 2.4, for the group).

We cannot yet say how much of that is employer demand. We added new job sources in late October, and the rates of Excel (2.4 to 3.1, then 17.6 to 34.9), git (1.0 to 1.2, then 1.6 to 3.8) and Power BI (0.3 or less, then 0.6 to 1.0) also jumped after that, which points to a change in which ads we hold, not only in what employers ask for. Python itself was 12.7 to 13.9 per 1,000 before and 7.7 to 12.6 after; we do not read that as falling demand for the same reason. What we can say about the level: LLM appears in 220 of the 1,094 remote Python ads we hold today, and in 13% of the 408 outside this week's new batch.

The rates for every skill in the table are in `skill-weekly-mentions.csv`.

## 3. Odoo

Active ads mentioning Odoo ranged from 1 to 4 a week from mid-August to early November, then reached 20 in the week of 2026-12-14 (`odoo-weekly-ads.csv`). Of the 47 Odoo ads we collected from November on, 41 came from Indonesian job boards. On 2026-12-22, 25 of the 27 active Odoo ads were office-based jobs in Indonesia; one was remote for a single region and one was regional. So Odoo work in Indonesia shows up mostly as office jobs, and remote Odoo jobs are rare in the ads we hold. Because our sources changed in the same period, this cannot tell whether Odoo demand as a whole is rising or falling.

## Files

| File | What it holds |
| --- | --- |
| `skills-listed-with-python.csv` | For each skill other than soft skills listed in at least 30 remote Python ads: active ads listing it together with Python, and how many of those are remote. As of 2026-12-22. |
| `skill-weekly-mentions.csv` | For the same skills, plus Python: ads mentioning the skill in each snapshot, all skill mentions in that snapshot, and the rate per 1,000. Snapshots for the weeks starting 2026-08-24, 09-21, 10-19, 11-16, 11-23, 11-30, 12-07 and 12-14. |
| `odoo-weekly-ads.csv` | Active ads mentioning Odoo, every week from 2026-08-17 to 2026-12-14. |
| `python-coskills.svg`, `llm-weekly-share.svg` | The two charts above. |

## Method and limits

- Skills come from each ad's skill list as we parsed it. Spellings of one skill are merged (for example "k8s" into Kubernetes, "Postgres" into PostgreSQL). Soft skills such as communication, and skills our dictionary does not know, are left out of the first table. "LLM" counts that term only; "LLMs" and "large language models" are separate entries and too small to change the picture.
- In the weekly file a skill counts only where at least 5 ads mention it in a snapshot. A blank cell means fewer than 5, not zero.
- The week starting 2026-12-21 is left out. Only its first snapshot exists so far. It includes the new batch of career pages, and its total (60,614 mentions, against 16,500 to 46,000 in earlier snapshots) is far off the earlier weeks; in it "LLM" and related terms read 8.9 per 1,000. We will publish it once the week is complete.
- The ads are the ones we collect: remote job boards, company career pages and, since late October, some Indonesian job boards. They describe these ads, not all hiring.

License: CC BY 4.0, like the rest of this repository. Please cite "Loker Dollar, python-skills-2026-12, 2026-12-22".
