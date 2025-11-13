# Overview

- **Purpose:** Quantify thermal comfort per space using **PMV/PPD** so teams can spot under/over-conditioned zones and tune setpoints/schedules. Marked **"Ready now"** given our existing IoT ingestion and room mapping.
- **Users / Stakeholders:** BIM Lead, Facilities/Ops, PM.
- **In-Scope (this phase):** PMV/PPD via indoor T/RH (air speed & MRT optional/assumed), space-level rollups, CSV export, run history metadata.
- **Out of Scope (this phase):** Advanced comfort models (dynamic clothing schedules, radiant panels modeling), automated control actions.
- **Data Preconditions:** Indoor T & RH streams mapped to spaces; consistent resampling/cleaning with our DS pipeline (outlier handling + monthly/hourly aggregations).
- **Dependencies:** ETL → TimescaleDB telemetry + project/sensor↔space relations; CSV/API export and run-history logging per platform spec.

---

# Implementation & Change Note

> **This prototype is iterative by design.** During implementation we may refine assumptions, thresholds, and data joins as real data is profiled. Any change that affects outputs or schemas will be versioned (e.g., `assumption_pack_version`, `ruleset_version`, `data_path_version`) and logged per `run_id`. Acceptance criteria (DoD) remain the gate for promotion to Revit; changes that alter DoD will be reviewed with stakeholders before adoption.

---

# Current Implementation Status

## **Research & Literature Review Phase (Week 1)**

- [x] **Literature Review**: Research on thermal comfort standards (ASHRAE 55-2023, ISO 7730)

- [x] **Technical Research**: YouTube videos and tutorials on PMV/PPD calculations

- [x] **Python Library Exploration**: Investigation of available libraries for thermal comfort calculations

- [x] **Standards Compliance**: Understanding of ASHRAE 55-2023 requirements and implementation approaches

- [x] **Algorithm Research**: Study of PMV/PPD mathematical models and implementation strategies

## **Data Foundation Phase (Week 1-2)**

- [x] **Data Loading**: Per-sensor CSV loading with standardized column names and metadata

- [x] **Data Preprocessing**: Timestamp conversion, column standardization, per-sensor processing architecture

- [x] **Data Validation**: Thermal comfort rule validation per sensor (8 sensors processed)

- [x] **Data Coverage Analysis**: Accurate gap detection and missing percentage calculation (531+ days per sensor)

- [x] **Data Quality Summary**: Comprehensive per-sensor quality assessment with recommendations

## **Data Cleaning Phase (Week 3)**

- [x] **Outlier Removal**: Basic outlier removal implemented (temperature, humidity bounds)

- [x] **Missing Value Handling**: - Interpolation strategies for data gaps not yet implemented

- [x] **Data Quality Logging**: - Track all cleaning operations for traceability

- [x] **Data Export**: - Cleaned data export

## **Feature Engineering (Week 3-4)**

- [x] **Thermal Comfort Parameters**: Add clothing, metabolic rate, air speed, MRT to data pipeline

- [x] **Feature Engineering**: Create derived features for PMV/PPD calculations

## **PMV/PPD Implementation (Week 4)**

- [x] **PMV/PPD Calculations**: ASHRAE 55-2023 thermal comfort algorithms

- [x] **Exploratory Data Analysis**

- [x] **Space-Level Rollups**: Comfort metrics aggregation and rankings

- [x] **Comfort Zone Analysis**: ASHRAE 55 comfort band classification

## **Report Generation & Integration (Week 5)**

- [x] **Thermal Comfort Dashboard**: Visualizations and space rankings

- [x] **Final Report Export**: CSV/API schema with PMV/PPD results, created demo video for stakeholders validation, integrated the data from the new sensors

- [x] **Coordinated with Jeremiah**: Discussion of integrating Thermal Comfort into Revit

- [x] Waiting for the stakeholder's validation of Prototype, experimentation, iteration

- [ ] Working on the Carlos' team feedback and suggestion

- [ ] **Revit Integration Prep**: Parameter mapping and color rules

---

# Objectives

- **O1 – Prototype runs end-to-end in Marimo.**
  - **Accept if:** On a sample site (≥3 spaces, ≥7 days of data) the dashboard computes PMV/PPD, shows space rankings and distributions, and flags data quality.
- **O2 – Data quality & coverage enforced.**
  - **Accept if:** Each reported space meets DS validation thresholds (units sane, ≤10% missing after resampling) and results are reproducible.
- **O3 – Traceable outputs & schema finalized.**
  - **Accept if:** CSV/API schema includes IDs, assumptions (clo/met, MRT handling), coverage flags, and a `run_id`; stored with run-history metadata.
- **O4 – Handoff gates met ("Promote to Revit").**
  - **Accept if:** Space GUID mapping is verified; CSV/API spec locked; demo export prepared; backlog tickets opened with Jeremiah for results table + API + parameter mapping.

---

# DoR/DoD

<table>
<tbody><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block">Field</p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><p class="editor-paragraph-block">Details</p></td></tr><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><strong>Inputs</strong></p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><ul class="list-disc pl-7 space-y-[--list-spacing-y] tight" data-tight="true"><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>IoT (indoor):</strong> Temperature (°C), RH (%), optional air speed (m/s), optional CO₂ (context), timestamps.</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Assumptions:</strong> clothing (clo), metabolic rate (met), MRT handling (assume MRT≈T_air if not provided).</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>BIM/Metadata:</strong> space/zone IDs, sensor→space mapping (room GUIDs).</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>ETL guarantees:</strong> Clean timestamps/units;</p></li></ul></td></tr><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><strong>Algorithm</strong></p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><ul class="list-disc pl-7 space-y-[--list-spacing-y] tight" data-tight="true"><li class="not-prose space-y-2"><p class="editor-paragraph-block">Clean/align time series per space (handle gaps/outliers).</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block">Compute <strong>PMV</strong> from T_air, RH, air speed, MRT, clo, met.</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block">Compute <strong>PPD</strong> from PMV.</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block">Aggregate to reporting windows (hour/day/month) and rollups; attach data-quality flags.</p></li></ul></td></tr><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><strong>Outputs</strong></p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><ul class="list-disc pl-7 space-y-[--list-spacing-y] tight" data-tight="true"><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Per interval:</strong> PMV, PPD, comfort_band (e.g., ASHRAE-55 bands).</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Per space rollups:</strong> mean PMV, median + IQR as robustness check (supporting stat), % time in comfort band, worst-hour PMV, data-quality flag, assumptions used.</p></li></ul></td></tr><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><strong>CSV / API Schema</strong></p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><code class="rounded bg-custom-background-80 px-[6px] py-[1.5px] font-mono font-medium text-orange-500 border-[0.5px] border-custom-border-200" spellcheck="false">project_id, space_id, space_name, ts_start, ts_end, t_air_c, rh_pct, air_speed_ms, mrt_c, clo, met, pmv, ppd_pct, comfort_band, sample_count, data_quality_flag, data_path_version, run_id</code></p></td></tr><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><strong>Pass / Fail (DoD)</strong></p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><ul class="list-disc pl-7 space-y-[--list-spacing-y] tight" data-tight="true"><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Functional:</strong> E2E run on ≥3 spaces with ≥7 days data.</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Data quality:</strong> ≤10% missing after resampling; outliers filtered.</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Traceability:</strong> export includes assumptions + coverage metrics + <code class="rounded bg-custom-background-80 px-[6px] py-[1.5px] font-mono font-medium text-orange-500 border-[0.5px] border-custom-border-200" spellcheck="false">run_id</code>.</p></li><li class="not-prose space-y-2"><p class="editor-paragraph-block"><strong>Reviewable:</strong> plots (time series &amp; distributions), rankings, CSV export.</p></li></ul></td></tr><tr style=""><td colspan="1" rowspan="1" colwidth="150" hidecontent="false" class="" style=""><p class="editor-paragraph-block"><strong>Demo Script</strong></p></td><td colspan="1" rowspan="1" colwidth="745" hidecontent="false" class="" style=""><p class="editor-paragraph-block">1) Select building + window, load IoT.</p><p class="editor-paragraph-block">2) Show assumptions (clo/met, MRT).</p><p class="editor-paragraph-block">3) Run PMV/PPD. (Pre-calculated)</p><p class="editor-paragraph-block">4) Show rankings, trends, comfort %.</p><p class="editor-paragraph-block">5) Export CSV; point out <code class="rounded bg-custom-background-80 px-[6px] py-[1.5px] font-mono font-medium text-orange-500 border-[0.5px] border-custom-border-200" spellcheck="false">run_id</code> &amp; data-quality flags.</p></td></tr></tbody>
</table>

# Data Preconditions

- **Sensors present:** Indoor T & RH required; Air speed and MRT optional (document default handling).
- **Coverage:** For each reported space, ≥7 consecutive days within the window, ≤10% gaps after resampling; otherwise mark `data_quality_flag='insufficient'` and optionally exclude from rollups.
- **Mapping:** Sensor→space mapping available (GUID/room name); no ambiguous mappings in reporting set.
- **Timebase:** Consistent timezone and resampling rules per DS pipeline (monthly means acceptable; for comfort, daily/hourly also useful).
- **Validation checks:** Apply MVP data validation (units, unrealistic values, missingness) before PMV/PPD.

---

# Promote-to-Revit Checklist (tied to Marimo gates)

**Marimo gates (must be GREEN before handoff):**

- ✅ Prototype runs end-to-end on sample site; unit checks pass.
- ✅ CSV/API schema finalized; fields/types/units locked.
- ✅ Space IDs verified against BIM (space GUIDs align and are stable).
- ✅ Demo export produced (with `run_id`, assumptions, coverage stats).

**Handoff → Integration (with Jeremiah):**

- Define/create backend **results table** for comfort metrics + history (store inputs/assumptions and rollups with `run_id`).
- Map Revit parameters (e.g., `ComfortIndex`, `%TimeInComfort`, `PPD`) to **Spaces**; define color rules in the add-in.
- Implement **API endpoints** to persist/fetch PMV/PPD and rollups; include versioning/assumption metadata.
- Ensure **Run History** visibility and export options (CSV/PDF) per platform spec.

---

# Estimated Timeline (5 weeks)

**Context:** Marked "Ready now" in the client feasibility list; leverages our IoT→ETL→TimescaleDB flow, monthly/hourly aggregations, validation checks, and run-history/export expectations.

## Week 1 — Research & Literature Review

- [x] **Literature Review**: Research thermal comfort standards (ASHRAE 55-2023, ISO 7730)

- [x] **Technical Research**: Study PMV/PPD calculation methods and algorithms

- [x] **Python Library Exploration**: Investigate available libraries for thermal comfort calculations

- [x] **Standards Compliance**: Understand ASHRAE 55-2023 requirements and implementation approaches

- [x] **Algorithm Research**: Study PMV/PPD mathematical models and implementation strategies

- [x] **Exit criteria:** Research complete; technical approach defined; standards compliance understood.

## Week 1-2 — Data Foundation & Validation

- [x] Confirm **sensor→space** mapping (stable GUIDs) and data coverage (≥7 consecutive days/space; ≤10% gaps after resampling).

- [x] Lock **assumption pack v0** (clo, met; MRT handling plan) and document versioning fields (`run_id`, `assumption_pack_version`, `data_path_version`).

- [x] Build Marimo **data pipeline**: load indoor T/RH, validate data quality, analyze coverage.

- [x] **Exit criteria:** Data preconditions met; data validation complete; quality assessment ready.

## Week 3 — Data Cleaning & Missing Value Handling

- [x] Complete **outlier removal** and data cleaning operations.

- [x] Implement **missing value interpolation** strategies for data gaps.

- [x] Create **data quality logging** for traceability.

- [x] Export **cleaned data** for next phase.

- [x] **Exit criteria:** Complete data cleaning phase; cleaned data export ready.

## Week 4 — Feature Engineering & PMV/PPD Implementation

- [x] Add **thermal comfort parameters** (clo, met, air speed, MRT) to data pipeline.

- [x] Implement **PMV/PPD calculations** using ASHRAE 55-2023 standards.

- [x] Add **space-level rollups**: % time in comfort band, rankings; tag data-quality flags.

- [x] **Exit criteria (DoD-prototype):** E2E run passes (this will be move to Revit for faster validation of the prototype); PMV/PPD calculations complete.

## Week 5 — Report Generation & Integration

- [x] Generate **thermal comfort dashboard** with visualizations and rankings.

- [x] Create **demo export** with PMV/PPD results and run metadata. Demo video for stakeholders.

- [x] Prepare **handoff materials** for Jeremiah integration.

- [x] **Exit criteria:** Complete thermal comfort analysis; ready for Revit integration.

---

## Deliverables by Week

- [x] **W1:** - Research, literature review, technical approach definition

- [x] **W1-2:** - Data foundation, validation, coverage analysis

- [x] **W3:** - Data cleaning, missing value handling, export

- [x] **W4:** - Feature engineering, PMV/PPD implementation

- [ ] **W5:** - Report generation, integration prep

## Risks & Mitigations

- **Data gaps/outliers** → 🔄 **CURRENT RISK** - Missing value handling strategies need implementation
- **Data cleaning complexity** → ⚠ **CURRENT RISK** - Interpolation and gap filling strategies
- **PMV/PPD algorithm complexity** → ⚠ **FUTURE RISK** - ASHRAE 55-2023 implementation complexity
- **Scope creep on visuals** → Keep Revit UI minimal for v1; prioritize accurate parameters + color rules; polish later.
