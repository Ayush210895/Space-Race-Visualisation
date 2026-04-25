# Space Race Visualisation

A portfolio-ready analytics project exploring the global space race through launch history, agency budgets, ISRO missions, satellite data, and a Tableau workbook. The original Tableau packaged workbook is preserved, and this repo now includes a reproducible Python reporting layer that can regenerate summary tables, SVG charts, and project metrics.

![Global launch attempts by year](outputs/figures/launches_by_year.svg)

## Project Highlights

- Profiled **4,324 global launch attempts** from 1957-2020 across **56 launch organizations** and **22 countries**.
- Measured an overall mission success rate of **89.71%** in the global launch-history dataset.
- Compared **2008-2020 space agency budgets** across 9 agencies, with **$512.84B** in total covered budget.
- Summarized **90 ISRO missions**, showing a **90.0%** success rate in the included ISRO dataset.
- Preserved the original Tableau workbook: `COMP&VIZ FINAL.twbx`.
- Added a dependency-free Python analysis package, generated outputs, tests, and GitHub Actions CI.

## Visual Outputs

| Launch volume | Top launch organizations |
| --- | --- |
| ![Launches by year](outputs/figures/launches_by_year.svg) | ![Top launch companies](outputs/figures/top_launch_companies.svg) |

| Top launch countries | Budget comparison |
| --- | --- |
| ![Top launch countries](outputs/figures/top_launch_countries.svg) | ![Agency budget totals](outputs/figures/agency_budget_totals.svg) |

## Repository Structure

```text
.
|-- COMP&VIZ FINAL.twbx              # Original Tableau packaged workbook
|-- Space_Corrected.csv              # Global launch history, 1957-2020
|-- SpaceMissions.csv                # Mission engineering sample
|-- Space Agency Budget.csv          # Agency budget comparison, 2008-2020
|-- isro.csv                         # ISRO mission data
|-- UCS-Satellite-Database-1-1-2022.xls
|-- src/space_race_viz/              # Reusable analysis package
|-- scripts/build_report.py          # Rebuilds tables, charts, and report
|-- outputs/                         # Generated summary artifacts
|-- tests/                           # Standard-library unit tests
`-- .github/workflows/tests.yml      # CI
```

## Reproduce The Analysis

This project intentionally uses only the Python standard library for the reproducible analysis layer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python scripts/build_report.py
python -m unittest discover -s tests
```

Generated files:

- `outputs/reports/space_race_summary.md`
- `outputs/tables/launches_by_year.csv`
- `outputs/tables/top_launch_companies.csv`
- `outputs/tables/top_launch_countries.csv`
- `outputs/tables/agency_budget_totals.csv`
- `outputs/tables/isro_outcomes.csv`
- `outputs/figures/*.svg`

## Current Summary

| Area | Result |
| --- | ---: |
| Global launch attempts | 4,324 |
| Coverage window | 1957-2020 |
| Launch organizations | 56 |
| Launch countries | 22 |
| Global mission success rate | 89.71% |
| ISRO mission success rate | 90.0% |
| Covered agency budget total | $512.84B |

## Tableau Workbook

The original Tableau workbook is included as `COMP&VIZ FINAL.twbx`. Use Tableau Desktop or Tableau Public to open it. The Python outputs in `outputs/` are designed to support the same story with transparent, reproducible summaries that are easy to inspect directly on GitHub.

## Why This Project Matters

This repo now shows both visualization craft and analytics engineering discipline: raw data is preserved, the Tableau deliverable remains available, and the supporting analysis can be regenerated, tested, and reviewed like production code.
