# Predictive Maintenance & Machine Learning Roadmap for Hauska BIM

## 1. Current Dataset Status

### Available Data

* **IoT/Telemetry Pipeline**: CSV (mock HouseTemp dataset) → ETL → TimescaleDB hypertables (`measurements`, `sensor_measurements`).
* **Metadata**: Revit elements, materials, sensor mappings stored in PostgreSQL.
* **Aggregation**: Monthly mean values, ISO-compliant (temperature, relative humidity).
* **Decision Matrix**: Rules for pairing interior vs exterior conditions when sensors are incomplete.

### Gaps

* Sparse and non-site-specific datasets (mainly mock/public climate data).
* Limited geometry/material diversity across projects.
* No ground-truth condensation failure labels (until Round 2 dataset).
* Simulation history persistence table not yet implemented.

---

## 2. Predictive Maintenance Maturity Ladder

### **Tier 0 – Baseline (Now, Q3 2025)**

**Method:** Deterministic ISO 13788 rules.

* Compute dew point, surface temperature, safety margin (Δθ).
* Monthly mean aggregation ensures consistency.
* Cognitive outputs: Δθ, risk flag, color-coded visualization in Revit.

🔹 *Delivers:* Early warnings, interpretable results.
🔹 *Predictive aspect:* Threshold crossing → preventive inspections.

---

### **Tier 1 – Enhanced Analytics (Q4 2025)**

**Method:** Feature engineering + descriptive analytics.

* Derived features: ΔT, ΔRH, safety margin.
* Trend analysis: % risky elements by category, multi-month trajectories.
* Sensor anomaly detection (e.g., RH > 100%).
* Dashboards for aggregated facility insights.

🔹 *Delivers:* Contextualized risks, better interpretability.
🔹 *Predictive aspect:* Detect degrading safety margins over time.

---

### **Tier 2 – Classical Machine Learning (Early, Q1 2026)**

**Method:** Supervised classification on Round 2 + synthetic/public datasets.

* Train logistic regression / XGBoost models.
* Features: ΔT, ΔRH, U-value, element category, IsExterior, IsGroundFloor.
* Goal: Faster risk ranking even with incomplete sensor coverage.
* Integration: ML results shown **alongside ISO** outputs (advisory, not replacing).
* Explainability: SHAP/feature importance for BIM integration.

🔹 *Delivers:* Data-driven prioritization, probabilistic risk scores.
🔹 *Predictive aspect:* Anticipate failure probability based on environmental conditions.

---

### **Tier 3 – Physics-Informed ML (2027)**

**Method:** PINNs / PIML surrogates.

* Integrate PDE-level hygrothermal simulations (heat + moisture transport).
* Train physics-informed models using sparse IoT data + synthetic simulations.
* Replace steady-state ISO checks with dynamic mold/condensation trajectory predictions.
* Use public/non-site-specific datasets + site data for cross-building learning.

🔹 *Delivers:* Fast surrogate simulations, generalization across typologies.
🔹 *Predictive aspect:* Time-to-failure forecasting → true predictive maintenance scheduling.

---

## 3. Roadmap Summary with Timeline

* **Q3 2025 (Now):** Tier 0 – ISO deterministic checks, safety margins, rule-based thresholds.
* **Q4 2025:** Tier 1 – Enhanced analytics, anomaly detection, dashboards.
* **Q1 2026:** Tier 2 – Early ML models trained on Round 2 + synthetic/public datasets.
* **2027:** Tier 3 – Physics-Informed ML (PIML) enabling transient, cross-building predictive maintenance.

---

## Appendix A: Why ML Takes Time

1. **Data Prep Dominates** – cleaning anomalies, validating ETL, aligning features.
2. **Ground Truth Scarcity** – ISO is simulation truth, Round 2 dataset brings real labels.
3. **Productionization ≠ Training** – need calibration, explainability, monitoring, UI integration.
4. **System Constraints** – backend response ≤30s forces staged rollout.
5. **PIML is Heavier** – requires PDE solvers, GPU time, synthetic runs.

👉 Training is fast. Making ML *trustworthy and usable in Revit* takes months.

---

## Appendix B: Bias Risk & Multi-Site IoT Strategy

### Current Risk

* All prototype IoT sensors are located in **Richland, Texas**.
* Models trained only on this site will **overfit to hot-humid climates**, failing to generalize globally.

### Role of Non-Site-Specific Data

* Public datasets (NOAA, OpenWeather, DOE reference years, Kaggle house-temp) provide **climate diversity**.
* Can generate **synthetic condensation labels** via ISO rules.
* Helps reduce bias but cannot fully replace diverse real-world IoT data.

### Recommendation to CTO & IoT Team

1. **Expand Pilot Sites:** Place IoT sensors in at least 3–4 diverse Köppen climates (humid, cold, arid, temperate/tropical).
2. **Dual Data Strategy:** Use Richland data for calibration + public datasets for breadth.
3. **Bias Monitoring:** Track ML performance by climate zone; report where predictions degrade.
4. **Expectation Management:** Until multiple sites exist, flag ML predictions as calibrated mainly for Richland-like climates.

👉 **Summary for CTO:** To make Hauska a global tool, IoT pilots must go beyond one site. Non-site-specific datasets help reduce bias, but climate-diverse real IoT deployments are essential.
