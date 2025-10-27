import marimo

__generated_with = "0.17.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # Plan: Pretrain broadly, calibrate locally, fail safe

    **1) Pretrain -> fine-tune -> adapt (3-phase)**

    * **Phase A (pretrain)**: learn generic load patterns on BDG2 (unsupervised) then LEAD 1.0 (supervised of labels)
    * **Phase B (site adaptation)**: ingest a short on-site warm-up window (>=2-4 weeks) and **recalibrate** model heads (thresholds/scaler) per meter/building: optionally fine-tune last layers.
    * **Phase C (continuous)**: enable **active learning** from operator feedback and periodic retraining (quarterly).

    **2) Calibrate to the site and per category meter before you alert anyone**

    * **Seasonality normalizer**: compute **hour-of-week baselines** on the site warm-up window; score anomalies on **residuals**, not raw kW/kWh.
    * **Quantile thresholds per meter**: set initial thresholds by the site's residual distribution (e.g., flag if residual >Q99 of the warm-up) rather than hard global cutoffs.
    * **Context alignment**: regress expected load vs **local OAT/holiday/schedule**; score on the weather-adjusted residual(prevents "hot day" false alarms).
    These steps keep the ML useful out-of-the-box while staying consistent with our DoR/DoD gates (coveragem unit/TS validation, and versioned assumptions).

    **3) Hybrid rules + ML (belt and suspenders)**
    * Run a **simple rolling z-score and ML score** in parallel; only alert when both agree or ML score is extreme.
    * This mirrors our staged approach (rules first, ML layered in) and improves precision for a demo.

    **4) Guardrails for the demo**
    * **Coverage gate**: if a meter has <30 days or >10% gaps -> **no ML alert**, show "insufficient data" badge and fall back to rules only.
    * **Uncertainty & abstentions**: when the model's confidence is low (near threshold), defer and log for review.
    * **Operator feedback button**: thumbs-up/down on each event -> feeds active learning backlog.

    **5) Versioning & traceability (non-negotiable)**

    Every run must stamp:
    * `run_id`, `assumption_pack_version`, `data_path_version`, `model_version`.
    * Record the **training dataset** (LEAD/BDG2 vs site), window dates, and calibration qunatiles.

    **6)Minimal data you need pre-demo (realistic)**
    * **Warm-up window**: 2-4 weeks of the site's hourly meters (+ local weather).
    * **Site metadata**: building type, floor area, nominal schedules/holidays.
    * **Feedback loop**: a quick label pass from facilities for the warm-up window ("obvious anomalies" yes/no).

    **7)Fast implementation checklist**
    * [ ] Ingest site warm-up -> compute **site scalers** (per-meter mean/std by hour-of-week)
    * [ ] Refit **thresholds from site quantiles** (e.g., 99th for high, 1st for low).
    * [ ] Train expected-load model vs **local OAT**; more **residuals**.
    * [ ] Fuse with pretrained ML score; use **AND/weighted** logic to alert.
    * [ ] Enforce coverage gates and log full run metadata.
  
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Demo Goal

    "Show that Hauska BIM learns building behavior, quantifies baseline savings for operators, and transforms those learnings into design feedback for future projects."

    ## Demo Objective Framework

    | Stakeholder                       | Demo Objective                                                                                                         | Hauska Output                                                                                | Investor Takeaway                                                   |
    | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
    | **Facility Managers (Ops)**       | Show that the system establishes a *baseline energy profile*, detects deviations, and quantifies energy/cost impact.   | “Anomaly detected = +12% deviation → ₱ X cost impact this week.”                             | “Operational intelligence drives immediate cost savings.”           |
    | **Architects / Designers**        | Show insights that map anomalies and performance to *form, materials, or envelope design* (e.g., overheating façades). | “Persistent heat load near glazing wall → consider higher SHGC glazing.”                     | “Design feedback loop from real operational data.”                  |
    | **Engineers (HVAC / Electrical)** | Show system-generated *recommendations* based on correlated anomalies.                                                 | “Frequent after-hours load spikes → suggest HVAC zoning or occupancy scheduling adjustment.” | “Predictive design–ops integration.”                                |
    | **Investors / Product Vision**    | Show platform extensibility — that each anomaly detected today improves future design decisions.                       | “We’re building a knowledge graph linking IoT behavior ↔ BIM geometry.”                      | “Hauska = self-learning digital twin with long-term defensibility.” |

    ## How to technically support these demo goals

    ### A. Baseline & Cost Savings (Facility Managers)
    #### 1. Compute baseline
    * Rolling 4-week of "hour-of-week" mean load.
    * Adjust by outdoor temperature (linear regression or simple degree-day normalization)

    ```python
    expected = model.predict(X_weather)
    residual = actual - expected
    savings_kwh = np.clip(-residual, 0, None).sum()
    savings_cost = savings_kwh * tariff_rate
    ```

    #### 2. Visualize it
    * "Baseline vs actual" line plot
    * "Cumulative energy saved (kWh/cost)" card

    #### 3. Communicate clearly
    * Energy anomalies avoided this month: ${cost} saved.
    * Add ROI per alert ("Avg. cost impact per anomaly: ${cost}").

    ### B. Design Feedback (Architects/Engineers)
    #### 1. Tag anomalies spatially
    * Map them to BIM/Revit elements (zone_id, system_id)
    * Correlate temperature or energy anomalies to **space geometry/envelope data**.

      ```sql
        SELECT zone_id, COUNT(*) AS anomalies
        FROM energy_anomalies
        JOIN revit_zones USING(zone_id)
        GROUP BY zone_id;
      ```

    #### 2. Aggregate insights
    * Glazing orientations: South facade -> 3x more heat anomalies
    * Top floor zones -> higher nighttime load
    * Material types (e.g., curtain wall vs solid wall)

    #### 3. Generate recommendations (rules-based to start)
    * Map patterns -> recommendations:
      | Pattern | Design Insight |
    |----------|----------------|
    | Persistent heat gain | Use higher insulation or low-E glazing |
    | Cooling load at night | Review HVAC zoning and controls |
    | High base load | Electrical load segmentation, standby reduction |

    #### 4. Deliver in dashboard or design view
    * For demo: color overly in floor plan or 3d or simple table with "recommendation tags"

      | Step | Scene                       | Message                                                                                                     |
    | ---- | --------------------------- | ----------------------------------------------------------------------------------------------------------- |
    | 1️⃣  | **Baseline Intelligence**   | “The system learns each building’s normal energy signature and sets an adaptive baseline.”                  |
    | 2️⃣  | **Anomaly Detection**       | “When load deviates, we quantify both technical deviation and cost impact.”                                 |
    | 3️⃣  | **Recommendation Layer**    | “We convert anomaly patterns into actionable design or maintenance insights.”                               |
    | 4️⃣  | **Design Feedback Example** | “Here’s a recurring heat anomaly on the west façade — the model suggests a shading coefficient adjustment.” |
    | 5️⃣  | **Business Story**          | “Every anomaly improves our design recommendation model — that’s Hauska’s self-learning twin.”              |

    #### 5. Architecture Implication
    * `energy_anomalies` table -> supports residuals and cost calculations
    * `revit_zone` or `geometry_id` link -> enables spatial mapping
    * Future pipeline can store derived features like `orientation`, `window_to_wall_ratio`, `material_conductivity`

    #### 6. Takeaway narrative
    _"We’re not just detecting anomalies — we’re quantifying value and feeding that insight back into design.
    Hauska bridges the gap between operations and architecture, turning every building into a teacher for the next."_
    """
    )
    return


if __name__ == "__main__":
    app.run()
