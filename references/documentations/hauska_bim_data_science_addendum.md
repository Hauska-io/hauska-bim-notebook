# Hauska BIM – Data Science Addendum

## Purpose
This addendum defines the **data science scope, workflows, and evaluation metrics** for the Hauska BIM Cognitive Tool. It complements the PRD, design document, and database schemas by highlighting how data science integrates with the platform’s architecture.

---

## 1. Data Science Scope

### Core Objectives
- **Simulation Validation**: Validate ISO 13788 condensation risk simulations using statistical and ML approaches.
- **Feature Engineering**: Transform raw IoT sensor data (temperature, humidity, pressure) into simulation-ready features.
- **Predictive Modeling**: Develop ML models that predict condensation risk, energy inefficiency, and structural issues.
- **Decision Support**: Provide interpretable insights for BIM managers and architects within Revit.

### Key Use Cases
1. **Condensation Risk Prediction (MVP+)**
   - Baseline: deterministic ISO decision matrix.
   - ML enhancement: supervised classification on labeled element outcomes.
2. **Anomaly Detection**
   - Detect faulty sensors, outliers, and inconsistent readings.
3. **Energy Performance Forecasting**
   - Predict energy loss using historical data + thermal properties.
4. **Climate Resilience Simulations (Future)**
   - Integrate weather APIs (NOAA, OpenWeather, USGS, FEMA) to simulate extreme events.

---

## 2. Data Pipeline for Data Science

### Ingestion & Storage
- **IoT Data**: CSV (MVP) → ETL → TimescaleDB hypertables (`measurements`, `sensor_measurements`).
- **Relational Metadata**: PostgreSQL (`projects`, `sensors`, `elements`, `materials`).
- **Simulation Results**: Future schema to persist inputs, outputs, and risk classifications.

### Preprocessing & Cleaning
- Outlier removal (sensor spikes, missing values).
- Resampling to monthly means (ISO compliance).
- Feature joins: element metadata ↔ sensor measurements ↔ materials.

### Feature Engineering
- ΔT = θ_inside – θ_outside.
- Relative Humidity gradient.
- Sensor density per element.
- Time-window aggregates (mean, min, max, rolling).
- Flags: IsExteriorElement, IsGroundFloor.

### Modeling Workflow
1. **Baseline Simulation** (ISO matrix).
2. **ML Model Training** (logistic regression → XGBoost → deep learning).
3. **Cross-Validation** with historical runs.
4. **Explainability** via SHAP/feature importance.

---

## 3. Evaluation Metrics

### Model-Level
- **Classification**: Accuracy, precision, recall, F1 on risk categories.
- **Regression (energy, climate)**: RMSE, MAE, R².
- **Anomaly Detection**: Precision@k, false positive rate.

### System-Level
- **Query Latency**: ≤ 30s backend response.
- **Simulation Consistency**: ≥ 95% reproducible results.
- **User Completion**: ≥ 80% of users complete full cognitive flow.
- **Scalability**: Handle thousands of sensors and millions of time-series points.

---

## 4. Future AI Extensions

- **Generative Surrogates**: Replace deterministic rules with ML-based surrogate models for faster simulations.
- **Active Learning**: Continuously retrain models on new project/sensor data.
- **Digital Twin Analytics**: Fuse BIM + IoT + weather data into predictive digital twins.
- **Natural Language UX**: Allow users to query Revit models in plain language for risk summaries.

---

## 5. Next Steps for Data Science Team
1. Establish **data validation pipeline** in ETL.
2. Define **training dataset** from MVP HouseTemp data.
3. Prototype **baseline ML model** for condensation risk classification.
4. Set up **evaluation dashboards** (CloudWatch + BI tools).
5. Collaborate with backend team to design **simulation results table** for history persistence.

