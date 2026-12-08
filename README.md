# Data and scripts for the survey "Reconfigurable Computing for Differential-Drive and Legged Robots: A Survey of Architectures and Demonstrated Evidence"

Mario Andrés Pastrana Triana and Daniel M. Muñoz, University of Brasilia, Brazil.

Version 1.0, December 2026.

This package holds the data behind every count, table, and figure of the survey, and the scripts that compute them. With it, a reader can check any judgment in the survey or reuse the corpus.

## What the package contains

| File or folder | Content |
|---|---|
| `SEARCH_QUERIES.md` | Every query of the registry search, with the records that it returned. The article refers to this file instead of printing the queries. |
| `data/expanded_scores.csv` | The extraction table, with one row per assessed report (156 rows). It gives the evidence level, the rubric credits, the score, the device, and the pages that support each judgment. Start here. |
| `data/expanded_assessed_studies.json` | The same 156 reports with all extracted fields and a short rationale for each rubric dimension. It also gives the rubric weights and the 11 records excluded after full-text reading, each with its reason. |
| `data/integration_patterns.json` | The integration pattern of each report, keyed by DOI, with the text cue that decided it. |
| `data/gap_agenda.csv` | The five research gaps (G1 to G5), with the proposed experiments and metrics. |
| `data/discovery/native/native_search_log.json` | The same queries in machine-readable form, with the request, the HTTP status, and the time of each one. |
| `data/discovery/native/prisma_counts.json` | Record counts at each stage of the automated triage. |
| `data/discovery/native/screening_table.csv` | All 4028 unique records of the registry search, with the triage decision, the stage at which a record left, and the reason. |
| `data/native_screening_decisions.csv` | The title-and-abstract screening decision, with a note, for the 188 new records kept by the triage. |
| `data/native_screening_summary.json` | Totals of that screening. |
| `data/expansion_intake.json` | The identity check of each full text: the DOI found inside the document, the page count, and the SHA-256 hash. |
| `data/expanded_summary.json` | Summary counts written by the analysis script. |
| `scripts/` | The four scripts that produce the tables, the figures, and `SEARCH_QUERIES.md`. |
| `output/tables/` | The LaTeX tables, as the scripts produce them. |
| `output/figures/` | The figures, as the scripts produce them, in PDF and PNG. |

## What the package does not contain

The package does not contain the full texts or the abstracts of the reviewed reports, because their copyright belongs to their publishers. Each report is identified by its DOI and can be obtained from its publisher.

Some fields name the local copy of a full text that the authors read. These are `source` in `expanded_assessed_studies.json`, and `file`, `path`, and `text_path` in `expansion_intake.json`. These files are not distributed. The page count and the SHA-256 hash record which file was read.

## Main fields of the extraction table

| Field | Meaning |
|---|---|
| `id` | Report identifier, also used as the citation key in the article. `S` marks the 19 reports of the earlier corpus, and `N` marks the reports added by the registry search. |
| `doi`, `title`, `year`, `publisher` | Bibliographic data of the report. |
| `platform` | Differential drive, Quadruped, Other wheeled, Other legged, or Transferable. Transferable means a component that was not demonstrated on an eligible robot. |
| `task` | Primary function: Perception, Localization, Planning, Control, or Middleware. |
| `family` | Study family. Reports of the same experimental work share a family. |
| `evidence_level` | Demonstrated evidence level, from 0 to 4 (E0 to E4, defined below). |
| `assessment_depth` | `read` means that the evaluation section was read in full. This holds for all 156 reports. |
| `hardware`, `timing`, `power`, `baseline`, `reproducibility` | Rubric credit for each reporting dimension: 1 for full credit, 0.5 for partial credit, and 0 for none. |
| `score` | Rubric score, from 0 to 100. |
| `board` | FPGA device or board, as reported. |
| `locator` | Pages, sections, figures, and tables of the full text that support the judgments. |

Some fields in `expanded_assessed_studies.json` exist only for the 19 reports of the earlier corpus, for example `implementation`, `timing_value`, and `power_kind`.

## Evidence levels

- **E0:** simulation or synthesis only.
- **E1:** execution on a board, of a kernel or of recorded data, without a plant in a feedback loop.
- **E2:** a physical device inside a feedback loop with a simulated robot or plant.
- **E3:** the FPGA takes part in an actuated task on a physical robot.
- **E4:** physical validation across several documented operating conditions, with quantitative robustness results. No report reaches E4.

## How the score is computed

Demonstrated deployment earns 10 points per evidence level, up to 40. The other dimensions earn their weight times their credit: hardware 15, timing 15, power 10, baseline 10, and reproducibility 10. For example, a report at E3 with credits 1, 0.5, 0, 0.5, and 0.5 scores 30 + 15 + 7.5 + 0 + 5 + 5 = 62.5. The article defines full and partial credit for each dimension.

## Search

The registry search ran on 16 October 2026 on six public interfaces: OpenAlex, Crossref (bibliographic field), Crossref (title field), arXiv, OpenAIRE, and PubMed. DBLP and Semantic Scholar failed, and the article reports these failures. `SEARCH_QUERIES.md` lists every query. The publication window is 1 January 2020 to 15 October 2026. The 19 reports with `S` identifiers come from an earlier structured search of publisher platforms, which the article describes.

## How to reproduce the tables and figures

Install Python 3 and the two libraries, then run the four scripts in this order:

```
python -m pip install -r requirements.txt
python scripts/analyze_expanded.py
python scripts/plot_search_flow.py
python scripts/plot_architecture.py
python scripts/build_search_queries.py
```

The first script must run first, because the second one reads the summary that it writes. The first three scripts write into `output/`, and the last one writes `SEARCH_QUERIES.md`. With Python 3.8.3, NumPy 1.24.3, and Matplotlib 3.7.3, they reproduce the files in `output/` exactly.

| Output | Item in the article |
|---|---|
| `figures/search_flow` | Fig. 1, records at each stage of the search |
| `figures/architecture_scope` | Fig. 2, scope of the survey (a schematic, drawn without data) |
| `figures/reporting_coverage` | Fig. 3, reporting completeness by rubric dimension |
| `figures/score_components` | Fig. 4, rubric score against evidence level |
| `figures/weight_sensitivity` | Fig. 5, sensitivity of the score to the deployment weight |
| `tables/pattern_table.tex` | Integration pattern against evidence level |
| `tables/platform_table.tex` | Reports by platform class and evidence level |
| `tables/function_table.tex` | Reports by primary function and evidence level |
| `tables/function_*.tex` | Every report, by function (split into parts in the article to fit one column) |
| `tables/physical_table.tex` | Reports with a physical robot (E3) or a simulated plant (E2) in the loop |
| `tables/gap_table.tex` | Research agenda |
| `tables/counts.tex` | Numbers quoted in the text |

The files `figures/evidence_map` and `tables/coverage_table.tex` are extra views of the same data and do not appear in the article.

## License

The data in `data/` and `output/` are released under the Creative Commons Attribution 4.0 International license (CC BY 4.0). The scripts in `scripts/` are released under the MIT License. See `LICENSE.md`.

## How to cite

Please cite the article and this repository (https://github.com/mario32123/Review_FPGA_Robotics).

M. A. Pastrana Triana and D. M. Muñoz, "Reconfigurable Computing for Differential-Drive and Legged Robots: A Survey of Architectures and Demonstrated Evidence," *IEEE Access*, submitted, 2026.
