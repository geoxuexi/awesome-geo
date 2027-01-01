# Directory data / 目录数据

`geo-directory.json` is a JSON array for the filterable directory on geoxuexi.cn. Snapshot date: 2027-01-01.

| Field | Type | Meaning |
|---|---|---|
| id | string | Stable unique identifier |
| name | string | English or international name |
| name_zh | string | Chinese display name |
| url | string or null | Official website; null if no official website was located |
| region | string | Global, China, or Global / APAC |
| category | string | Monitoring Tool, Optimization Platform, Citation & Media, Agency, Open Source & Learning |
| pricing_transparent | string | **Public** or **Contact Only** |
| pricing_note | string | English pricing details |
| pricing_note_zh | string | Chinese pricing details |
| pricing_url | string or null | Official page checked for pricing |
| case_study_status | string | **Named Public Cases**, **Anonymous Cases Only**, or **No Public Cases** |
| case_study_url | string or null | Direct public case page; may also point to an anonymous case |
| case_study_note / case_study_note_zh | string | Case details in English and Chinese |
| complaint_check_status | string | Dated, neutral public-feedback status in Chinese |
| complaint_check_status_en | string | Same status in English |
| complaint_sources | string[] | Source URLs for public feedback |
| verified_at | string | Check date, YYYY-MM-DD |
| summary_en / summary_zh | string | Short descriptions |
| live_check | object | Result of the official website availability check |

Monthly changes: [2027-01 changelog](changelogs/geo-directory-2027-01.md).

The original vendor workbook is not included in this repository.

Repository / 仓库: [https://github.com/geoxuexi/awesome-geo](https://github.com/geoxuexi/awesome-geo) · [Raw JSON](https://raw.githubusercontent.com/geoxuexi/awesome-geo/main/data/geo-directory.json)
