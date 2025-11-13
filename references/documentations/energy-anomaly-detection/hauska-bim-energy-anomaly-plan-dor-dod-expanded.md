# Hauska BIM - Energy Anomaly Detection – DoR / DoD with Estimated Timeline

## 📖 Overview
The Energy Anomaly Detection report is part of the "Ready Now" simulations outlined in the client feasibility list.
It leverages the IoT→ETL→TimescaleDB data pipeline to identify abnormal energy usage at space, meter, or building level.
This prototype focuses on rule/statistical-based anomaly detection (rolling baseline + z-score threshold), with validation against outdoor temperature and occupancy signals. Outputs will first be delivered via a Marimo dashboard with CSV/JSON exports, and later integrated into Revit views for color-coded element visualization.
In this phase, the functionality will be delivered as an **on-demand simulation within Marimo and Revit**, intended for **architects and BIM managers** to visualize anomalies during design/model review.
This is **not a live monitoring feature for facilities engineers**. Facilities/operations integration may follow in a future phase, once continuous IoT feeds are incorporated into the product roadmap.
* * *

## 🎯 Objective
*   Detect unusual energy consumption patterns using historical baselines and contextual features.
*   Provide both **point-level anomaly logs** and **space/meter-level summaries**.
*   Enable facilities teams to identify operational inefficiencies, wasted energy, or faults.
*   Deliver outputs in a structured schema for **integration into the BIM/Revit add-in**.
*   Enable **Revit users (architects, BIM managers)** to generate anomaly insights **on-demand** for model validation and design-stage decision support.
*   Reserve **live monitoring for facilities engineers** as a **future scope** once sufficient real-time data and operational integrations are available.
* * *

## 📝 Implementation & Change Note
*   This DoR/DoD is aligned with the Hauska BIM Data Science MVP Work Plan.
*   Methodology: Start with simple baseline + residual methods (rolling mean, regression on OAT) before considering ML models.
*   Assumptions (thresholds, residual cutoffs) are version-controlled and logged with `assumption_pack_version`.
*   Integration: Only schema prep in Phase 1. Revit coding will be handled in Phase 2 by the add-in developer.
* * *

## 📊 DoR / DoD Summary Table

| **Category** | **Definition of Ready (DoR)** | **Definition of Done (DoD)** |
| ---| ---| --- |
| **Inputs** | Energy data streams (kWh/kW) + context (Temp, occupancy proxy, calendar) | Used consistently in pipeline |
| **Data Quality Gates** | ≥30 days, ≤10% gaps, validated units | Preprocessing applied, gaps handled |
| **Assumptions** | Thresholds, rolling window length, missingness strategy documented | Assumptions logged (`assumption_pack_version`) |
| **Schema** | Draft schema: `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class}` | Frozen schema v1, JSON + CSV export |
| **Processing** | Resampling & preprocessing implemented | Anomaly detection pipeline stable (rolling baseline + z-score) |
| **Outputs** | Draft per-point anomaly log | Per-point + per-space summary available |
| **Traceability** | Run ID, data path versioning set | Run history fully logged |
| **Integration** | Schema skeleton aligned with backend expectations | Sample payloads validated; Promote-to-Revit gates GREEN |

* * *

## 📋 Data Preconditions (DoR Gate)
*   Energy consumption streams must cover ≥30 days per meter/space.
*   Missing data rate ≤10% after resampling.
*   Units confirmed (all in kWh or kW).
*   Timestamps standardized to ISO-8601.
*   Sensor IDs mapped to project element IDs (if available).
*   Assumption pack v0 locked (baseline method, z-score threshold).
* * *

## 🚦 Promote-to-Revit Checklist
Before handoff to Jeremiah (Revit developer), the following must be true:
- [ ]     Schema v1 frozen and documented.
- [ ]     Sample JSON and CSV payloads generated.
- [ ]     Results validated for at least 3 spaces/meters.
- [ ]     Classification mapping defined (`safe`, `near`, `risk`).
- [ ]     Run history logging enabled (`run_id`, versions).
- [ ]     Backlog tickets created: Revit importer, parameter bindings, color rules, UI panel.
* * *

## 📅 Estimated Timeline (5 Weeks)

### Week 1 — Data Preconditions & Research (Owner: MJ)
- [ ]     Confirm energy data coverage (≥30 days per space/meter).
- [ ]     Audit missingness & units.
- [ ]     Research anomaly detection baselines (ASHRAE EUI, Building Data Genome, rolling window).
- [ ]     **Exit criteria:** Preconditions met, assumption pack drafted.

### Week 2 — Data Foundation & Prototype Skeleton (Owner: MJ)
- [ ]     Implement data resampling & preprocessing.
- [ ]     Build Marimo skeleton: load data for 2–3 meters, plot consumption vs. baseline.
- [ ]     Draft schema: `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly}`.
- [ ]     **Exit criteria:** Prototype anomaly plots visible; schema skeleton ready.

### Week 3 — End-to-End (E2E) Prototype (Owner: MJ)
- [ ]     Scale to ≥5 meters/spaces.
- [ ]     Add anomaly rule engine (z-score threshold + rolling residual).
- [ ]     Add per-space summary (counts/% anomalies).
- [ ]     Demo v0 to stakeholders (live walkthrough of Marimo prototype).
- [ ]     **Exit criteria:** E2E anomaly pipeline stable.

### Week 4 — Validation & Rollups (Owner: MJ)
- [ ]     Validate anomalies vs. weather/occupancy context.
- [ ]     Add rankings (most anomalous spaces).
- [ ]     Freeze schema v1 with rollup fields.
- [ ]     **Exit criteria:** Schema stable; backlog tickets for integration opened.

### Week 5 — Report Generation & Revit Prep (Owner: MJ + Jeremiah)
- [ ]     Build Marimo dashboard: anomaly log + trend plots + summary tables.
- [ ]     **Live demo again** (optional, if you want to show final E2E run).
- [ ]     Produce demo video (2–3 min screencast) + user flow storyboard for stakeholder communication and adoption.
- [ ]     Export CSV/JSON; confirm schema matches DB spec.
- [ ]     Prepare Promote-to-Revit handoff (parameter mapping, color rules, minimal test fetch).
- [ ]     **Exit criteria:** Demo v1 anomaly dashboard; outputs integration-ready, demo video + user flow story board + dashboard for the stakeholders to experiment with.