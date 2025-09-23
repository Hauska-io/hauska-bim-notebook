# Hauska BIM — Thermal Comfort (PMV/PPD): Plan & DoR/DoD

# Overview
*   **Purpose:** Quantify thermal comfort per space using **PMV/PPD** so teams can spot under/over-conditioned zones and tune setpoints/schedules. Marked **"Ready now"** given our existing IoT ingestion and room mapping.
*   **Users / Stakeholders:** BIM Lead, Facilities/Ops, PM.
*   **In-Scope (this phase):** PMV/PPD via indoor T/RH (air speed & MRT optional/assumed), space-level rollups, CSV export, run history metadata.
*   **Out of Scope (this phase):** Advanced comfort models (dynamic clothing schedules, radiant panels modeling), automated control actions.
*   **Data Preconditions:** Indoor T & RH streams mapped to spaces; consistent resampling/cleaning with our DS pipeline (outlier handling + monthly/hourly aggregations).
*   **Dependencies:** ETL → TimescaleDB telemetry + project/sensor↔space relations; CSV/API export and run-history logging per platform spec.

* * *
# Implementation & Change Note (paste into each report)
> **This prototype is iterative by design.** During implementation we may refine assumptions, thresholds, and data joins as real data is profiled. Any change that affects outputs or schemas will be versioned (e.g., `assumption_pack_version`, `ruleset_version`, `data_path_version`) and logged per `run_id`. Acceptance criteria (DoD) remain the gate for promotion to Revit; changes that alter DoD will be reviewed with stakeholders before adoption.

* * *
# Current Implementation Status (Updated - Corrected)

## ✅ **COMPLETED - Research & Literature Review Phase (Week 1)**
*   **Literature Review**: Research on thermal comfort standards (ASHRAE 55-2023, ISO 7730)
*   **Technical Research**: YouTube videos and tutorials on PMV/PPD calculations
*   **Python Library Exploration**: Investigation of available libraries for thermal comfort calculations
*   **Standards Compliance**: Understanding of ASHRAE 55-2023 requirements and implementation approaches
*   **Algorithm Research**: Study of PMV/PPD mathematical models and implementation strategies

## ✅ **COMPLETED - Data Foundation Phase (Week 1-2)**
*   **Data Loading**: Per-sensor CSV loading with standardized column names and metadata
*   **Data Preprocessing**: Timestamp conversion, column standardization, per-sensor processing architecture
*   **Data Validation**: Thermal comfort rule validation per sensor (8 sensors processed)
*   **Data Coverage Analysis**: Accurate gap detection and missing percentage calculation (531+ days per sensor)
*   **Data Quality Summary**: Comprehensive per-sensor quality assessment with recommendations

## **IN PROGRESS - Data Cleaning Phase (Week 3)**
*   **Outlier Removal**: Basic outlier removal implemented (temperature, humidity bounds)
*   **Missing Value Handling**: ❌ **PENDING** - Interpolation strategies for data gaps not yet implemented
*   **Data Quality Logging**: ❌ **PENDING** - Track all cleaning operations for traceability
*   **Data Export**: ❌ **PENDING** - Cleaned data export not yet completed

## ❌ **PENDING - Feature Engineering (Week 3-4)**
*   **Thermal Comfort Parameters**: Add clothing, metabolic rate, air speed, MRT to data pipeline
*   **Feature Engineering**: Create derived features for PMV/PPD calculations

## ❌ **PENDING - PMV/PPD Implementation (Week 4)**
*   **PMV/PPD Calculations**: ASHRAE 55-2023 thermal comfort algorithms
*   **Space-Level Rollups**: Comfort metrics aggregation and rankings
*   **Comfort Zone Analysis**: ASHRAE 55 comfort band classification

## ❌ **PENDING - Report Generation & Integration (Week 5)**
*   **Thermal Comfort Dashboard**: Visualizations and space rankings
*   **Final Report Export**: CSV/API schema with PMV/PPD results
*   **Revit Integration Prep**: Parameter mapping and color rules

* * *
# Objectives (this phase) - CORRECTED STATUS

*   **O1 – Prototype runs end-to-end in Marimo.** ❌ **PENDING**
*   **Current Status:** Data foundation complete, data cleaning in progress (35% of end-to-end)
*   **Accept if:** On a sample site (≥3 spaces, ≥7 days of data) the dashboard computes PMV/PPD, shows space rankings and distributions, and flags data quality.
*   **O2 – Data quality & coverage enforced.** ✅ **COMPLETED**
*   **Current Status:** 8 sensors validated, 531+ days coverage, ≤10% missing data enforced
*   **Accept if:** Each reported space meets DS validation thresholds (units sane, ≤10% missing after resampling) and results are reproducible.
*   **O3 – Traceable outputs & schema finalized.** ❌ **PENDING**
*   **Current Status:** Basic schema defined, versioning and run_id pending
*   **Accept if:** CSV/API schema includes IDs, assumptions (clo/met, MRT handling), coverage flags, and a `run_id`; stored with run-history metadata.
*   **O4 – Handoff gates met ("Promote to Revit").** ❌ **PENDING**
*   **Current Status:** PMV/PPD calculations not implemented
*   **Accept if:** Space GUID mapping is verified; CSV/API spec locked; demo export prepared; backlog tickets opened with Jeremiah for results table + API + parameter mapping.

* * *
# DoR/DoD - CORRECTED STATUS

| Field | Current Status | Details |
| ---| --- | --- |
| **Inputs** | ✅ **COMPLETE** | **IoT (indoor):** Temperature (°C), RH (%), optional air speed (m/s), optional CO₂ (context), timestamps.<br>**Assumptions:** clothing (clo), metabolic rate (met), MRT handling (assume MRT≈T\_air if not provided).<br>**BIM/Metadata:** space/zone IDs, sensor→space mapping (room GUIDs).<br>**ETL guarantees:** Clean timestamps/units;<br> |
| **Algorithm** | 🔄 **IN PROGRESS** | Clean/align time series per space (handle gaps/outliers). 🔄 **OUTLIER REMOVAL DONE, MISSING VALUES PENDING**<br>Compute **PMV** from T\_air, RH, air speed, MRT, clo, met. ❌ **PENDING**<br>Compute **PPD** from PMV. ❌ **PENDING**<br>Aggregate to reporting windows (hour/day/month) and rollups; attach data-quality flags. ❌ **PENDING**<br> |
| **Outputs** | ❌ **PENDING** | **Per interval:** PMV, PPD, comfort\_band (e.g., ASHRAE-55 bands).<br>**Per space rollups:** mean PMV, median + IQR as robustness check (supporting stat), % time in comfort band, worst-hour PMV, data-quality flag, assumptions used.<br> |
| **CSV / API Schema** | 🔄 **PARTIAL** | `project_id, space_id, space_name, ts_start, ts_end, t_air_c, rh_pct, air_speed_ms, mrt_c, clo, met, pmv, ppd_pct, comfort_band, sample_count, data_quality_flag, data_path_version, run_id` |
| **Pass / Fail (DoD)** | 🔄 **IN PROGRESS** | **Functional:** E2E run on ≥3 spaces with ≥7 days data. 🔄 **DATA FOUNDATION READY, CLEANING IN PROGRESS**<br>**Data quality:** ≤10% missing after resampling; outliers filtered. 🔄 **OUTLIERS FILTERED, MISSING VALUES PENDING**<br>**Traceability:** export includes assumptions + coverage metrics + `run_id`. ❌ **PENDING**<br>**Reviewable:** plots (time series & distributions), rankings, CSV export. ❌ **PENDING**<br> |
| **Demo Script** | ❌ **PENDING** | 1) Select building + window, load IoT. ✅ **DONE**<br>2) Show assumptions (clo/met, MRT). ✅ **DONE**<br>3) Run PMV/PPD. ❌ **PENDING**<br>4) Show rankings, trends, comfort %. ❌ **PENDING**<br>5) Export CSV; point out `run_id` & data-quality flags. ❌ **PENDING**<br> |

* * *
# Data Preconditions - CORRECTED STATUS
*   **Sensors present:** Indoor T & RH required; Air speed and MRT optional (document default handling). ✅ **COMPLETE - 8 sensors processed**
*   **Coverage:** For each reported space, ≥7 consecutive days within the window, ≤10% gaps after resampling; otherwise mark `data_quality_flag='insufficient'` and optionally exclude from rollups. ✅ **COMPLETE - 531+ days per sensor**
*   **Mapping:** Sensor→space mapping available (GUID/room name); no ambiguous mappings in reporting set. ✅ **COMPLETE - Mock space mapping implemented**
*   **Timebase:** Consistent timezone and resampling rules per DS pipeline (monthly means acceptable; for comfort, daily/hourly also useful). ✅ **COMPLETE - Timestamp standardization implemented**
*   **Validation checks:** Apply MVP data validation (units, unrealistic values, missingness) before PMV/PPD. ✅ **COMPLETE - Thermal comfort validation rules enforced**

* * *

# Promote-to-Revit Checklist (tied to Marimo gates) - CORRECTED STATUS
**Marimo gates (must be GREEN before handoff):**
*   🔄 Prototype runs end-to-end on sample site; unit checks pass. **DATA FOUNDATION READY, CLEANING IN PROGRESS**
*   CSV/API schema finalized; fields/types/units locked. **BASIC SCHEMA READY, PMV/PPD FIELDS PENDING**
*   ✅ Space IDs verified against BIM (space GUIDs align and are stable). **MOCK MAPPING IMPLEMENTED**
*   ❌ Demo export produced (with `run_id`, assumptions, coverage stats). **PENDING DATA CLEANING COMPLETION**

**Handoff → Integration (with Jeremiah):**
*   Define/create backend **results table** for comfort metrics + history (store inputs/assumptions and rollups with `run_id`). **PENDING**
*   Map Revit parameters (e.g., `ComfortIndex`, `%TimeInComfort`, `PPD`) to **Spaces**; define color rules in the add-in. **PENDING**
*   Implement **API endpoints** to persist/fetch PMV/PPD and rollups; include versioning/assumption metadata. **PENDING**
*   Ensure **Run History** visibility and export options (CSV/PDF) per platform spec. **PENDING**

* * *
# Estimated Timeline (5 weeks) - CORRECTED STATUS
**Context:** Marked "Ready now" in the client feasibility list; leverages our IoT→ETL→TimescaleDB flow, monthly/hourly aggregations, validation checks, and run-history/export expectations.

# Estimated Timeline (5 weeks) - UPDATED STATUS
**Context:** Marked "Ready now" in the client feasibility list; leverages our IoT→ETL→TimescaleDB flow, monthly/hourly aggregations, validation checks, and run-history/export expectations.

## Week 1 — Data Preconditions & Prototype Skeleton (Owner: MJ) 🔄 **IN PROGRESS**
*   ✅ Confirm **sensor→space** mapping (stable GUIDs) and data coverage (≥7 consecutive days/space; ≤10% gaps after resampling).
*   ✅ Lock **assumption pack v0** (clo, met; MRT handling plan) and document versioning fields (`run_id`, `assumption_pack_version`, `data_path_version`).
*   �� Build Marimo **skeleton**: load indoor T/RH, compute PMV/PPD for 1–2 spaces, basic plots. **DATA LOADING & VALIDATION COMPLETE, PMV/PPD PENDING**
*   **Exit criteria:** Data preconditions met; first PMV/PPD values computed; initial CSV schema draft. **PARTIALLY MET - PMV/PPD CALCULATIONS PENDING**

## Week 2 — End-to-End (E2E) Marimo Prototype (Owner: MJ) ❌ **PENDING**
*   ❌ Scale to ≥3 spaces; enforce DS validation (units sanity, outlier removal, missingness gating).
*   ❌ Add **rollups**: % time in comfort band, rankings; tag data-quality flags.
*   ❌ Finalize **CSV/API schema skeleton** (IDs, timestamps, metrics, flags, `run_id`).
*   ❌ **Demo v0** to stakeholders; collect feedback.
*   **Exit criteria (DoD-prototype):** E2E run passes; schema skeleton stable for backend design.

## Week 3 — Handoff Prep & Backlog with Jeremiah (Owners: MJ + Jeremiah) ❌ **PENDING**
*   ❌ Freeze **schema v1** and **assumptions panel**; add run-history fields per platform spec.
*   ❌ Open **backlog tickets**: results table design, persist/fetch API, Revit parameter mapping (`ComfortIndex`, `%TimeInComfort`, `PPD`) and color rules.
*   ❌ Define **DB schema** for results + history (`run_id`, inputs/assumptions, rollups).
*   **Exit criteria:** "Promote-to-Revit" gates GREEN on the Marimo side; integration tickets ready.

## Week 4 — Backend & Revit Integration (Owner: Jeremiah; support: MJ) ❌ **PENDING**
*   ❌ Implement **results table(s)** and **API endpoint(s)** to persist/fetch comfort metrics with version metadata.
*   ❌ Validate payloads with MJ's sample exports; resolve any schema edge cases.
*   ❌ Draft Revit parameter bindings and color rules (spec first; minimal UI).
*   **Exit criteria:** API returns expected records; sample data visible in a test Revit view (even if UI is barebones).

## Week 5 — Integration Test, QA, and Sign-off (Owners: MJ + Jeremiah) ❌ **PENDING**
*   ❌ Run **E2E**: data → PMV/PPD → API persist → Revit fetch & color map.
*   ❌ Check **quality gates**: coverage thresholds, reproducibility, run-history logging, export (CSV/PDF).
*   ❌ **Demo v1** to management; capture changes via version fields; close tickets / open polish tasks if needed.
*   **Exit criteria (Go/No-Go):** All DoD + Promote-to-Revit checks pass; ready to move to the next report.

* * *
## Deliverables by Week - UPDATED STATUS
*   **W1:** �� **IN PROGRESS** - Preconditions log ✅, assumption pack v0 ✅, Marimo skeleton 🔄 (data loading/validation complete, PMV/PPD pending), schema draft 🔄.
*   **W2:** ❌ **PENDING** - Marimo E2E prototype + CSV export, Demo v0.
*   **W3:** ❌ **PENDING** - Finalized schema v1, backlog tickets, DB schema design.
*   **W4:** ❌ **PENDING** - API + results tables live; Revit parameter mapping spec; test fetch.
*   **W5:** ❌ **PENDING** - E2E demo v1; QA report; sign-off.

## Risks & Mitigations - UPDATED
*   **Ambiguous sensor→space mapping** → ✅ **MITIGATED** - Audit and fix joins early (W1) completed.
*   **Data gaps/outliers** → 🔄 **CURRENT RISK** - Enforce DS validation gates and flag `data_quality_flag` (don't block E2E).
*   **Scope creep on visuals** → Keep Revit UI minimal for v1; prioritize accurate parameters + color rules; polish later.

# Questions/Clarifications:
Note: For any questions, kindly put also the block link.
Example: \[Question 1\] - \[Block Link\]