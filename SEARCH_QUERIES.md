# Search queries

This file lists every query of the registry search of the survey "Reconfigurable Computing for Differential-Drive and Legged Robots: A Survey of Architectures and Demonstrated Evidence".

- Executed on 2026-10-16, between 13:55 and 14:09 UTC.
- Publication window: 2020-01-01 to 2026-10-15.
- Crossref queries were restricted to these publishers: IEEE (member 263), Elsevier (member 78), Springer Nature (Springer) (member 297), Springer Nature (Nature) (member 339), Wiley (member 311), Taylor & Francis (member 301), Hindawi (Wiley archive) (member 98).
- The queries returned 5480 records with duplicates, and 4028 unique records remained after duplicate removal.

"Records returned" counts the records that a query retrieved, before duplicate removal. Some interfaces rank records by relevance and return only their first results. The totals that these interfaces report are given as logged, and they are not Boolean result counts.

## Summary

| Interface | Queries | Records returned | Status |
|---|---:|---:|---|
| OpenAlex | 8 | 423 | OK |
| Crossref (bibliographic field) | 8 | 2400 | OK |
| Crossref (title field) | 12 | 2400 | OK |
| arXiv | 6 | 86 | OK |
| OpenAIRE | 4 | 124 | OK |
| PubMed | 1 | 47 | OK |
| DBLP | 6 | 0 | Failed: anti-bot challenge (HTTP 202) |
| Semantic Scholar | 4 | 0 | Failed: too many requests (HTTP 429) |
| **Total** | **49** | **5480** | |

## OpenAlex

All OpenAlex queries share this block of FPGA terms, followed by `AND` and a topic clause:

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing")
```

### OA01: 76 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND ("mobile robot" OR "mobile robots" OR "differential drive" OR "differential-drive" OR "wheeled robot" OR "ground vehicle" OR ugv)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=76`

### OA02: 28 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND ("legged robot" OR quadruped OR hexapod OR biped OR "walking robot" OR locomotion OR "central pattern generator")
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=28`

### OA03: 19 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND (slam OR "simultaneous localization and mapping" OR "visual odometry") AND (robot OR robotic)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=19`

### OA04: 62 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND ("path planning" OR navigation OR "motion planning") AND (robot OR robotic)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=62`

### OA05: 51 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND (localization OR "state estimation" OR "particle filter" OR "kalman filter") AND (robot OR robotic)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=51`

### OA06: 18 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND (ros OR "robot operating system" OR middleware) AND (robot OR robotic)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=18`

### OA07: 44 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND ("motor control" OR "fuzzy control" OR "pid" OR "gait") AND (robot OR robotic)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=44`

### OA08: 125 records

```text
(fpga OR "field programmable gate array" OR "field-programmable gate array" OR zynq OR "soc fpga" OR "reconfigurable hardware" OR "reconfigurable computing") AND (accelerator OR "hardware acceleration" OR "hardware/software co-design") AND (robot OR robotic OR robotics)
```

Request: `https://api.openalex.org/works`  
Logged by the interface: `api_reported_total=125`


## Crossref (bibliographic field)

### CR01: 300 records

```text
FPGA mobile robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=145552`

### CR02: 300 records

```text
FPGA quadruped legged robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=74421`

### CR03: 300 records

```text
FPGA SLAM robot accelerator
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=82090`

### CR04: 300 records

```text
FPGA path planning mobile robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=235311`

### CR05: 300 records

```text
FPGA robot localization hardware
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=116271`

### CR06: 300 records

```text
FPGA robot control reconfigurable
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=520743`

### CR07: 300 records

```text
Zynq SoC robot navigation
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=169515`

### CR08: 300 records

```text
FPGA central pattern generator robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `api_reported_total=213197`


## Crossref (title field)

### CT01: 200 records

```text
FPGA mobile robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=99942 (not a Boolean total)`

### CT02: 200 records

```text
FPGA quadruped robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=56934 (not a Boolean total)`

### CT03: 200 records

```text
FPGA legged robot locomotion
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=59699 (not a Boolean total)`

### CT04: 200 records

```text
FPGA hexapod robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=56536 (not a Boolean total)`

### CT05: 200 records

```text
FPGA SLAM accelerator
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=19237 (not a Boolean total)`

### CT06: 200 records

```text
FPGA path planning robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=136005 (not a Boolean total)`

### CT07: 200 records

```text
FPGA robot localization
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=86032 (not a Boolean total)`

### CT08: 200 records

```text
FPGA robot navigation
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=73101 (not a Boolean total)`

### CT09: 200 records

```text
Zynq robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=46945 (not a Boolean total)`

### CT10: 200 records

```text
reconfigurable robot control FPGA
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=371826 (not a Boolean total)`

### CT11: 200 records

```text
FPGA visual odometry robot
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=111878 (not a Boolean total)`

### CT12: 200 records

```text
FPGA central pattern generator
```

Request: `https://api.crossref.org/works`  
Logged by the interface: `relevance_match_count=106837 (not a Boolean total)`


## arXiv

### AX01: 12 records

```text
all:(FPGA AND "mobile robot")
```

Request: `https://export.arxiv.org/api/query?search_query=all%3A%28FPGA+AND+%22mobile+robot%22%29&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending`  
Logged by the interface: `entries_in_feed=17 (window-filtered)`

### AX02: 2 records

```text
all:(FPGA AND (quadruped OR legged OR hexapod))
```

Request: `https://export.arxiv.org/api/query?search_query=all%3A%28FPGA+AND+%28quadruped+OR+legged+OR+hexapod%29%29&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending`  
Logged by the interface: `entries_in_feed=2 (window-filtered)`

### AX03: 4 records

```text
all:(FPGA AND SLAM AND robot)
```

Request: `https://export.arxiv.org/api/query?search_query=all%3A%28FPGA+AND+SLAM+AND+robot%29&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending`  
Logged by the interface: `entries_in_feed=4 (window-filtered)`

### AX04: 2 records

```text
all:(FPGA AND "path planning" AND robot)
```

Request: `https://export.arxiv.org/api/query?search_query=all%3A%28FPGA+AND+%22path+planning%22+AND+robot%29&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending`  
Logged by the interface: `entries_in_feed=2 (window-filtered)`

### AX05: 63 records

```text
cat:cs.RO AND all:(FPGA OR Zynq)
```

Request: `https://export.arxiv.org/api/query?search_query=cat%3Acs.RO+AND+all%3A%28FPGA+OR+Zynq%29&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending`  
Logged by the interface: `entries_in_feed=84 (window-filtered)`

### AX06: 3 records

```text
cat:eess.SY AND all:(FPGA AND robot)
```

Request: `https://export.arxiv.org/api/query?search_query=cat%3Aeess.SY+AND+all%3A%28FPGA+AND+robot%29&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending`  
Logged by the interface: `entries_in_feed=3 (window-filtered)`


## OpenAIRE

### OE01: 50 records

```text
FPGA mobile robot
```

Request: `https://api.openaire.eu/search/publications?keywords=FPGA+mobile+robot&format=json&size=50&page=1&fromDateAccepted=2020-01-01&toDateAccepted=2026-10-15`  
Logged by the interface: `api_reported_total=72 (window-filtered)`

### OE02: 4 records

```text
FPGA quadruped
```

Request: `https://api.openaire.eu/search/publications?keywords=FPGA+quadruped&format=json&size=50&page=1&fromDateAccepted=2020-01-01&toDateAccepted=2026-10-15`  
Logged by the interface: `api_reported_total=4 (window-filtered)`

### OE03: 22 records

```text
FPGA SLAM robot
```

Request: `https://api.openaire.eu/search/publications?keywords=FPGA+SLAM+robot&format=json&size=50&page=1&fromDateAccepted=2020-01-01&toDateAccepted=2026-10-15`  
Logged by the interface: `api_reported_total=22 (window-filtered)`

### OE04: 48 records

```text
FPGA robot navigation
```

Request: `https://api.openaire.eu/search/publications?keywords=FPGA+robot+navigation&format=json&size=50&page=1&fromDateAccepted=2020-01-01&toDateAccepted=2026-10-15`  
Logged by the interface: `api_reported_total=48 (window-filtered)`


## PubMed

### PM01: 47 records

```text
(FPGA[Title/Abstract]) AND (robot*[Title/Abstract]) AND ("2020"[Date - Publication] : "2026"[Date - Publication])
```

Request: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28FPGA%5BTitle%2FAbstract%5D%29+AND+%28robot%2A%5BTitle%2FAbstract%5D%29+AND+%28%222020%22%5BDate+-+Publication%5D+%3A+%222026%22%5BDate+-+Publication%5D%29&retmax=100&retmode=json`  
Logged by the interface: `api_reported_total=47`


## DBLP

### DB01: 0 records

```text
FPGA mobile robot
```

Request: `https://dblp.org/search/publ/api?q=FPGA+mobile+robot&format=json&h=100&f=0`  
Failed: anti-bot challenge (HTTP 202).

### DB02: 0 records

```text
FPGA quadruped robot
```

Request: `https://dblp.org/search/publ/api?q=FPGA+quadruped+robot&format=json&h=100&f=0`  
Failed: anti-bot challenge (HTTP 202).

### DB03: 0 records

```text
FPGA SLAM accelerator
```

Request: `https://dblp.org/search/publ/api?q=FPGA+SLAM+accelerator&format=json&h=100&f=0`  
Failed: anti-bot challenge (HTTP 202).

### DB04: 0 records

```text
FPGA path planning robot
```

Request: `https://dblp.org/search/publ/api?q=FPGA+path+planning+robot&format=json&h=100&f=0`  
Failed: anti-bot challenge (HTTP 202).

### DB05: 0 records

```text
FPGA robot localization
```

Request: `https://dblp.org/search/publ/api?q=FPGA+robot+localization&format=json&h=100&f=0`  
Failed: anti-bot challenge (HTTP 202).

### DB06: 0 records

```text
reconfigurable robot locomotion FPGA
```

Request: `https://dblp.org/search/publ/api?q=reconfigurable+robot+locomotion+FPGA&format=json&h=100&f=0`  
Failed: anti-bot challenge (HTTP 202).


## Semantic Scholar

### S201: 0 records

```text
FPGA mobile robot navigation
```

Request: `https://api.semanticscholar.org/graph/v1/paper/search?query=FPGA+mobile+robot+navigation&year=2020-2026&limit=100&fields=title%2Cabstract%2Cyear%2CpublicationDate%2CexternalIds%2Cvenue%2CpublicationTypes%2CcitationCount%2Cauthors%2CopenAccessPdf`  
Failed: too many requests (HTTP 429).

### S202: 0 records

```text
FPGA quadruped legged robot control
```

Request: `https://api.semanticscholar.org/graph/v1/paper/search?query=FPGA+quadruped+legged+robot+control&year=2020-2026&limit=100&fields=title%2Cabstract%2Cyear%2CpublicationDate%2CexternalIds%2Cvenue%2CpublicationTypes%2CcitationCount%2Cauthors%2CopenAccessPdf`  
Failed: too many requests (HTTP 429).

### S203: 0 records

```text
FPGA SLAM accelerator robot
```

Request: `https://api.semanticscholar.org/graph/v1/paper/search?query=FPGA+SLAM+accelerator+robot&year=2020-2026&limit=100&fields=title%2Cabstract%2Cyear%2CpublicationDate%2CexternalIds%2Cvenue%2CpublicationTypes%2CcitationCount%2Cauthors%2CopenAccessPdf`  
Failed: too many requests (HTTP 429).

### S204: 0 records

```text
FPGA path planning robot hardware
```

Request: `https://api.semanticscholar.org/graph/v1/paper/search?query=FPGA+path+planning+robot+hardware&year=2020-2026&limit=100&fields=title%2Cabstract%2Cyear%2CpublicationDate%2CexternalIds%2Cvenue%2CpublicationTypes%2CcitationCount%2Cauthors%2CopenAccessPdf`  
Failed: too many requests (HTTP 429).

---

Written by `scripts/build_search_queries.py` from `data/discovery/native/native_search_log.json`. Do not edit this file by hand.
