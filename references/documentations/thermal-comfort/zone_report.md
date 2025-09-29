You are an expert Python + Marimo engineer. Build a production-ready, reactive Marimo app that generates the “Thermal Comfort Zone Report” exactly per the template below.

# Context
- Environment: Python 3.11+, marimo[recommended], pandas, numpy, altair.
- Data source: one combined CSV or multiple per-room CSVs.
- Schema (columns): 
  ["timestamp","t_air_c","rh_pct","air_speed_ms","t_air_secondary","pressure_hpa",
   "sensor_id","mrt_c","clo","met","room_id","zone_id","pmv","ppd_pct","comfort_band"]
- Comfort rule (default): within_80ppd := (ppd_pct <= 20). Also compute within_90ppd := (ppd_pct <= 10).
- We already created a baseline Marimo file named `zone_report_marimo.py`. Generate a new one from scratch named **report_template_marimo.py** that includes the full report packaging, export, and UX described below (do not reuse or import from the previous file).

# Report Template (must implement, end-to-end)
## Cover Page
- Fields (interactive inputs): Project Name (text), Run Date (auto, editable), Assumption Pack (structured: clo, met, MRT method as text inputs), Data Coverage (auto from data date range).
- Display these in a “card” at the top; render as Markdown block for export.
- Include a “Run ID” (UUID4) generated on each run or when user clicks “New Run ID”.

## Executive Summary (1 page view)
- Overall project comfort score:
  - % hours within 80% band (PPD ≤ 20)
  - % hours within 90% band (PPD ≤ 10)
- Top 5 problem zones with drivers:
  - For each zone: % Hours within 80% PPD, Avg PMV, Top Driver (High RH / Low RH / High temp / Low temp / High air speed / Low air speed / High MRT / Low MRT), and Flag:
      - 🟢 ≥ 80%
      - 🟠 70–<80%
      - 🔴 < 70%
- Provide a compact summary table and an ordered list (1..5).

## Zone-level Results (tables & charts)
- **Table**: zone-by-zone compliance with these columns:
  | Zone | % Hours within 80% PPD | % Hours within 90% PPD | Avg PMV | Top Driver | Flag |
  - Sortable by any column via a dropdown + direction radio.
- **Chart A (Hours of Discomfort)**: bar chart, per zone, per day (sum of hours where PPD > threshold=20 by default). Date range filter applies.
- **Chart B (PMV Small Multiples)**: per-zone PMV time series (facet), date-filtered.
- **Revit Snapshot placeholder**: show an image upload widget or a static placeholder (e.g., “/static/revit_snapshot.png”). If a path is provided by the user, render it below the charts with a caption.

## Appendix
- Download links/buttons:
  - Cleaned & filtered PMV/PPD timeseries CSV (respect current filters).
  - Zone Report table CSV (respect sort & filters).
- Metadata block:
  - Sensor coverage (count rows per zone; % of timestamps available vs range).
  - Assumption pack details (clo, met, MRT method).
  - Run ID.

# Interactivity / UX (must be reactive)
- Controls row pinned near top:
  - Date range picker (auto min/max from data).
  - Sort-by dropdown & direction radio.
  - PPD threshold number input (default 20) that recomputes within_80ppd.
  - Zone/Room multi-select; “Select All” checkbox.
- All tables and charts must update when any control changes.
- Use a **single shared state cell** that:
  1) Resolves `zone_field_name` ("room_id" by default, switchable to "zone_id" via dropdown).
  2) Applies date filter + zone filter once.
  3) Recomputes within_80ppd and within_90ppd from the current PPD threshold(s).
  4) Exposes `dff` (filtered dataframe) and `zone_field_name` to all downstream cells.

# Data logic
- If multiple CSVs provided, infer `room_id` from the dict key when missing.
- Force dtypes numerically where appropriate; drop rows with null `timestamp`.
- Derived fields:
  - date, hour, month from timestamp
  - within_80ppd := (ppd_pct <= threshold_80), threshold_80 default 20
  - within_90ppd := (ppd_pct <= 10)
- Top Driver heuristic (per zone):
  - Compare feature means during discomfort vs comfort using standardized effect size (|Δmean| / std) among: t_air_c, rh_pct, air_speed_ms, mrt_c.
  - Map to labels with direction (High/Low).
  - If not enough data, return "—".

# Visuals (Altair)
- Chart A: Hours of Discomfort per zone per day (stack not required). Tooltip: zone, date, hours.
- Chart B: PMV over time small multiples (facet by zone). Tooltip: zone, timestamp, PMV, PPD.
- Both use `dff` and `zone_field_name` from shared state (no re-filtering inside chart cells).

# Cover page + Executive Summary rendering
- Render markdown blocks with the key metrics; provide a compact grid/table layout using mo.ui or mo.md.
- Include a button to regenerate Run ID (UUID4) and refresh the markdown.

# Exports
- Buttons to save:
  - `zone_report.csv` (current table)
  - `timeseries_filtered.csv` (dff with key columns)
- Print-to-PDF instructions: ensure the app layout prints cleanly (A4), minimal color background, include headings for each section.

# File output structure
- Single file: `report_template_marimo.py` (self-contained Marimo app).
- Save artifacts next to the notebook file.
- If no data loaded, show friendly placeholders (“No data in this date range.”).

# Quality constraints / acceptance criteria
- No duplicated logic across cells: filtering & thresholds only in shared state cell.
- All controls are reactive; changing any control updates summary, table, charts, and export content.
- Robust to empty states and missing columns (create empty columns if needed).
- Clear section headings in the UI: “Cover Page”, “Executive Summary”, “Zone-level Results”, “Appendix”.
- Lint-friendly, readable functions for: load_data(), compute_zone_report(), compute_top_drivers().

# Deliverables
- Provide the full `report_template_marimo.py` with:
  - `app = mo.App()` and `@app.cell` cells.
  - A top cell listing pip install instructions in a comment.
  - Example placeholders for COMBINED_CSV and DATASETS dict.
  - Minimal CSS tweaks (if supported) so the report prints cleanly.

Now, generate the complete `report_template_marimo.py`.
