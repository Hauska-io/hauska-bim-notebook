
### **Data Science Plan of Action: Hauska BIM Cognitive Tool**

**Overall Goal:** To leverage data science to validate and enhance the analytical capabilities of the Hauska BIM tool, transitioning it from a rule-based simulation engine to a data-driven predictive platform.

The plan is structured in three phases:

1.  **Phase 1: Foundational Analysis & Validation**
2.  **Phase 2: Prototyping & Quick Wins**
3.  **Phase 3: Machine Learning Roadmap**

---

### **Phase 1: Foundational Analysis & Validation (Current Sprint)**

**Objective:** To rigorously assess our current simulation logic, establish a baseline for data quality, and formally document the limitations of our existing dataset.

*   **Task 1.1: Simulation Logic Validation**
    *   **Action:** Conduct a formal review of the condensation risk simulation's rule-based logic as detailed in the `Interior-Exterior-Temperature-Decision-Matrix.md`.
    *   **Details:** I will compare the implemented logic against the referenced ISO 13788 standard to verify its fidelity and document any assumptions or deviations.
    *   **Deliverable:** A **Simulation Validation Report** outlining the findings.

*   **Task 1.2: Exploratory Data Analysis (EDA) of the MVP Dataset**
    *   **Action:** Perform a deep statistical analysis of the `House Temperature Dataset`.
    *   **Details:** This analysis will identify data distributions, correlations between sensors, and time-series patterns. This directly addresses the data gaps we discussed and will provide a clear picture of the dataset's biases and limitations.
    *   **Deliverable:** An EDA notebook and a **Data Gap Analysis Report**.

*   **Task 1.3: Define Data Quality & Integrity Strategy**
    *   **Action:** Create a formal strategy for managing data quality as we transition from static files to real-time IoT streams.
    *   **Details:** This document will propose methods for handling missing data, detecting anomalies, and correcting for sensor drift, directly addressing the concerns we identified for production.
    *   **Deliverable:** A **Data Quality & Integrity Strategy** document.

### **Phase 2: Prototyping & Quick Wins (Next 1-2 Sprints)**

**Objective:** To demonstrate the value of data science by enriching our current dataset and developing a proof-of-concept unsupervised ML model.

*   **Task 2.1: External Data Integration Prototype**
    *   **Action:** As outlined in the `PRD`, I will develop a prototype script to integrate public weather data (e.g., from OpenWeather or NOAA) with our existing sensor dataset.
    *   **Details:** By aligning external weather data with our internal sensor timestamps, we can create a richer dataset for more nuanced analysis, even without real-time feeds.
    *   **Deliverable:** A Python script for data enrichment and a sample enriched dataset.

*   **Task 2.2: Unsupervised Anomaly Detection Model**
    *   **Action:** Build and test an unsupervised machine learning model to detect anomalous readings in the sensor data.
    *   **Details:** While we lack the outcome labels for supervised prediction, we can use this model to automatically flag potential sensor errors or unusual environmental events, providing immediate diagnostic value.
    *   **Deliverable:** A prototype anomaly detection model and a report of its findings on the MVP dataset.

### **Phase 3: Machine Learning Roadmap (Next Quarter)**

**Objective:** To outline the long-term strategy for developing and integrating supervised machine learning models.

*   **Task 3.1: Define Data Acquisition Requirements for Predictive Modeling**
    *   **Action:** Specify the data required to train the predictive models we discussed (e.g., condensation probability, energy forecasting).
    *   **Details:** The primary requirement will be the collection of **labeled outcome data**—that is, records indicating that condensation or another event of interest actually occurred. I will define the schema and potential methods for acquiring this data (e.g., user feedback, specialized sensors).
    *   **Deliverable:** A **Data Requirements for Predictive Modeling** document.

*   **Task 3.2: Machine Learning Development Roadmap**
    *   **Action:** Create a high-level plan for building, validating, and deploying predictive models based on the project's adopted PIML strategy.
    *   **Details:** This roadmap will detail the implementation of a hybrid model that uses our existing ISO 13788 simulation as a baseline and a neural network to learn and correct predictions based on real-world data. It will cover model architecture, the formulation of a physics-informed loss function, a validation strategy, and a plan for integrating model outputs (e.g., a "CondensationRiskProbability" parameter) into the Revit add-in.
    *   **Reference:** The full research and strategy is documented in `docs/documentations/PIML_Research_and_Strategy.md`.
    *   **Deliverable:** A formal **Machine Learning Development Roadmap**.

---

This phased approach ensures we build a robust and validated foundation before moving on to more complex predictive features.
