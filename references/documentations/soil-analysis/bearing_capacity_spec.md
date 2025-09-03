# Bearing Capacity & Stability Assessment (with Integrated ML Enhancements)

## Overview
**Purpose:** Evaluate whether the soil can safely support the building’s foundation and highlight any risk of failure due to soil weakness. This feature computes the geotechnical **Factor of Safety (FS)** against bearing capacity using established formulas (e.g. Terzaghi’s bearing capacity theory) and augments the analysis with machine learning for deeper insights. It answers the question: *“Is the soil strong enough to support the building, or is there a risk of structural failure due to soil weakness?”*. The output includes a clear risk rating for the foundation (e.g. **Low**, **Medium**, or **High** risk) and a color-coded 3D visualization of foundation elements (footings, slabs) annotated with their FS values.

**Approach:** The assessment operates in two layers – a **deterministic calculation layer** for core FS computations, and an **ML-driven enhancement layer** that adds probabilistic evaluation, predictive modeling, and anomaly detection on top of the base results. The ML components are tightly integrated into the workflow as value-added diagnostics rather than optional afterthoughts. The deterministic formulas ensure compliance with engineering standards, while the machine learning layer improves diagnostic power, speed, and decision support without replacing the core calculations.

**Integration with Hauska BIM Platform:** This feature aligns with the existing Hauska BIM architecture for data and visualization. The Revit add-in front-end provides the user interface to run the analysis and view results, while the backend (NestJS + TimescaleDB) handles heavy computations and data management. Results are written back to Revit as shared parameters on foundation elements (e.g. FS value, risk category, anomaly flag), enabling in-model visualization and scheduling. All analysis metadata is also stored in the backend – including input assumptions and outcomes – to support historical queries and audits. When the model is exported to decentralized storage (IPFS), the foundation’s FS results and ML-derived metadata are included, ensuring long-term traceability of the analysis.

---

## Core Deterministic FS Calculation
- **Inputs:** Soil strength parameters (cohesion *c*, friction angle *φ*, unit weight *γ*), foundation geometry (width, depth, shape), and applied loading (building loads or pressure). Soil properties can be defined in the BIM model via an associated “Soil” material or project dataset (stored in the PostgreSQL/JSON material metadata store), or retrieved from public geotechnical data sources (e.g. USGS soil database) if available. Default values or user inputs are used where site-specific data is lacking.
- **Computation:** The add-in (or backend service) calculates the **ultimate bearing capacity** using methods like Terzaghi’s equation, Meyerhof’s theory, or code-prescribed formulas, then divides by an appropriate safety factor. For example, Terzaghi’s bearing capacity formula (summing contributions from cohesion, surcharge, and soil weight) provides the theoretical capacity, which is compared against the actual foundation pressure to yield FS. The calculation considers factors such as foundation depth and shape via correction factors. All assumptions (e.g. chosen formula, safety factor value) are documented for the user.
- **Output (Deterministic):** For each foundation element, an **FS value** is obtained (e.g. FS = 2.5). An FS above 1.0 indicates the soil can support the load with that margin; typical design criteria require FS ≥ 2–3 for safety. Using predefined thresholds, the system classifies the foundation’s status:
  - *Low Risk (Safe)* – FS well above required minimum (e.g. FS ≥ 3.0).
  - *Medium Risk (Monitor)* – FS is marginal (within acceptable range but lower margin, e.g. 1.5–3.0).
  - *High Risk (Unsafe)* – FS is near or below failure threshold (e.g. FS < 1.5).  

These risk categories are initially determined by rule-based thresholds on the deterministic FS result. They will be refined by the ML layer (below). Each element’s FS value and category are written to that element’s parameters in Revit, and the **foundation elements are color-coded** (e.g. green for Low risk, yellow for Medium, red for High) directly in the BIM model for immediate visualization. Engineers and BIM managers can thus see at a glance which footings are critical. The core FS calculation provides a reliable, explainable baseline for safety assessment, forming the backbone that the machine learning enhancements build upon.

---

## Machine Learning Enhancements for Bearing Capacity

### 1. Probabilistic FS Classification
- **Description:** Provides a probabilistic evaluation of safety using ML classification models (e.g. logistic regression, XGBoost) trained on soil failure data and simulations.
- **Benefits:** Adds a factor of safety under uncertainty, giving probability-based warnings even when FS > 1.0.
- **Integration:** Runs in the backend after deterministic FS, outputs confidence-based risk categories stored with deterministic results.

### 2. ML Surrogate Models for FS Estimation
- **Description:** Surrogate regression models (ANN, ensemble trees) replicate FEM or Monte Carlo simulations for rapid FS estimates.
- **Benefits:** Near-instant “what-if” analysis without heavy computation.
- **Integration:** Backend parallel computation; ML-predicted FS is logged alongside deterministic FS for validation.

### 3. Soil Property Inference via ML
- **Description:** ML-driven inference of missing soil parameters using public datasets (e.g. USGS), nearby site reports, or IoT sensors.
- **Benefits:** Reduces garbage-in-garbage-out risk, provides realistic starting values.
- **Integration:** Backend service returns estimated soil values with confidence ranges, logged transparently in database.

### 4. Anomaly Detection & Alerts
- **Description:** Monitors input data and FS results for anomalies (e.g. unusual soil values, outlier FS).
- **Benefits:** Acts as QC and early warning system; helps avoid misinterpretation of faulty data.
- **Integration:** Backend ML service flags anomalies, surfaced in Revit UI with warnings or icons.

---

## Output, Visualization, and Data Management
- **Revit Visualization:** Footings/slabs color-coded (green/yellow/red) by ML-informed risk level. FS values and anomalies visible in dockable panel.  
- **Reports:** Exportable summaries of FS values, risk ratings, anomalies. Worst-case element and overall foundation risk flagged.  
- **Data Storage:** Results persisted in TimescaleDB with input/output pairs for retraining ML. Historical runs stored for traceability.  
- **IPFS Export:** FS values and ML classifications embedded into exported BIM metadata for long-term verification.

---

## Data Sources and Extensibility (Corrected)
At this stage, the **Bearing Capacity & Stability Assessment** is still in the **planning phase**. Unlike the condensation risk simulation (already production-ready), the soil and foundation analysis module is not yet connected to live data sources.

- **Current Status:**  
  - Only the condensation risk simulation is operational in production.  
  - Bearing capacity assessment is scoped and defined but not yet integrated with external datasets.  

- **Next Phase – Data Source Collection:**  
  - **Site-specific data:** Borehole logs, geotechnical lab tests (c, φ, γ).  
  - **Public datasets:** USGS soil maps, national geotechnical surveys, geological service APIs.  
  - **Future IoT data:** Settlement sensors, penetrometer readings linked to BIM.  

- **Extensibility Plan:**  
  - Collected data will flow through the Hauska ETL pipeline (CSV → TimescaleDB).  
  - ML models for soil inference and FS surrogates will be trained/refined.  
  - Public APIs for soil/climate data listed in production requirements will be connected in this phase.  

📌 **Summary:** The system is not yet ready to connect to soil/climate APIs for bearing capacity. The current deliverable is a **specification**, and the next milestone is **data collection and integration**.

---

## Alignment with Hauska BIM Architecture
- **Revit Add-in (Front-End):** Provides UI and visualization inside Revit; triggers backend via API.  
- **Backend (Analysis Engine):** Orchestrates deterministic FS and ML modules, persists results.  
- **Data Flow:** Future soil/IoT data will connect through ETL → TimescaleDB → ML models → Revit overlays.  
- **Extensibility:** Ready for integration with USGS, NOAA, and other public providers in the future roadmap.

---

## Conclusion
The **Bearing Capacity & Stability Assessment** feature enriches Hauska BIM with geotechnical intelligence by combining **deterministic FS formulas** and **ML enhancements**. Deterministic methods ensure transparency and engineering compliance, while ML adds probabilistic classification, surrogates, property inference, and anomaly monitoring. Though currently in the **planning phase**, with the next step being **data source collection**, the feature provides a clear path to integration. Once implemented, it will allow BIM users to proactively identify foundation risks and make data-driven design choices, aligning with Hauska’s cognitive BIM vision.
