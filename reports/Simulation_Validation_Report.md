# Simulation Validation Report

**Date:** August 22, 2025
**Author:** Senior Data Scientist

## 1. Objective

This report documents the validation of the condensation risk simulation model implemented in the Hauska BIM Cognitive Tool. The objective is to verify that the core logic aligns with established industry standards, specifically **ISO 13788:2012**.

## 2. Methodology

The validation was conducted by comparing the project's internal technical documentation against a public summary of the ISO 13788:2012 standard. The key project documents reviewed were:

1.  `docs/documentations/provided_by_client/Surface Condensation Simulation Rules.pdf`
2.  `docs/documentations/provided_by_client/Interior-Exterior-Temperature-Decision-Matrix.md`

## 3. Findings

The review confirms that the project's simulation logic is a faithful and correct implementation of the principles outlined in the ISO 13788 standard.

*   **Core Calculation Alignment:** The simulation's method of calculating the temperature factor at the internal surface (`f_Rsi`) and using it to determine the internal surface temperature is consistent with the methodology described in ISO 13788.

*   **Risk Threshold Alignment:** The concept of using a "critical surface humidity" (defaulting to 80% RH) to determine the dew point temperature for risk assessment is also directly aligned with the standard.

*   **Practical Implementation:** The `Interior-Exterior-Temperature-Decision-Matrix.md` provides a robust, rule-based model for selecting appropriate indoor (θ_i) and outdoor (θ_e) temperatures from available sensor data. This is a necessary and well-reasoned practical extension of the standard's theoretical framework, designed to handle real-world data variability and incompleteness.

*   **Limitations Acknowledgement:** The project's simulation correctly adopts the same limitations as the ISO 13788 standard, functioning as a steady-state ("snapshot") analysis that does not account for factors like moisture storage (hygroscopic capacity) or air leakage.

## 4. Conclusion & Recommendation

The current condensation risk simulation is a valid implementation of the relevant parts of the ISO 13788 standard. The logic is sound and well-documented.

No immediate corrections to the core simulation logic are required. The data science workstream can proceed to the next planned task.

**Next Step:** Proceed with **Task 1.2: Exploratory Data Analysis (EDA) of the MVP Dataset** as outlined in the Data Science Plan.
