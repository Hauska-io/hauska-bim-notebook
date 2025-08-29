# Hauska BIM – Data Science MVP Work Plan

## Purpose

This document defines the **responsibilities of the Data Science team during the MVP phase** of the Hauska BIM Cognitive Tool. It clarifies what is already implemented in the condensation risk simulation (ISO 13788 rules) and what remains for Data Science to ensure quality, reliability, and actionable insights.

---

## 1. Data Validation & ETL Checks

* Verify CSV → ETL → TimescaleDB pipeline stores correct **timestamps, units, and values**.
* Detect anomalies: missing data, unrealistic values (e.g., RH > 100%, temp < –50 °C).
* Confirm **monthly mean aggregation** is applied consistently (ISO compliance).

---

## 2. Simulation Benchmarking & Sanity Checks

* Compare Hauska outputs with **reference tools** (WUFI, TRISCO) where possible.
* Document systematic deviations (ISO often overestimates persistent condensation).
* Flag categories/elements where simulation appears too lenient or too conservative.

---

## 3. Feature Engineering (for Cognitive Insights)

* Derive key features:

  * ΔT = θ\_inside – θ\_outside.
  * ΔRH = RH\_inside – RH\_outside.
  * Safety margin = T\_surface – T\_dewpoint.
* Store these as **cognitive parameters** in Revit for richer visualization.
* Suggest thresholds for “At Risk / Near Threshold” classification refinement.

---

## 4. Analytics & Visualization Extensions

* Enhance interpretation of simulation results beyond MVP outputs:

  * % risky elements by **category** (walls, roofs, floors).
  * **Trend analysis** across multiple months or runs (currently per-session only).
  * Provide explanatory context: why is an element risky (e.g., poor U-value + high RH).
* Propose external **monitoring dashboards** (e.g., BI tools) for aggregated insights.

---

## 5. Simulation Traceability

* Propose schema extension to store **simulation history** (inputs, outputs, parameters).
* Define minimum logging standard per run: date, dataset, element count, risk outcomes.
* Support creation of an **evaluation dashboard** to monitor simulation consistency.

---

## 6. System KPIs & Quality Metrics (Data Science Scope)

* % of elements returning valid results (target ≥95%).
* Simulation reproducibility across repeated runs.
* Consistency of monthly mean aggregation.
* Distribution of classification outcomes (avoid all elements always “Safe”).
* Statistical anomaly detection in results.

⚠️ **Note:** Engineering owns infrastructure KPIs (backend latency ≤30s, Revit model overhead <15%). Data Science focuses on **simulation quality and statistical reliability**.

---

## Deliverables for MVP

* Validation report: ETL + simulation outputs.
* Benchmark note: ISO vs high-fidelity tools (if available).
* Feature list: engineered metrics for risk analysis.
* Proposal: schema for simulation history persistence.
* Dashboard mockup: monitoring KPIs & anomaly detection.

---

✅ With ISO 13788 already implemented in the backend, Data Science ensures the MVP is not just functional but **scientifically credible, traceable, and extensible** for future predictive modeling.
