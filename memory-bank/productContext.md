# Product Context

This document outlines the "why" behind the Hauska BIM project. It details the problems the product aims to solve, its intended functionality, and the desired user experience.

*   **Problem Space:**
    *   **Limited Environmental Insights:** Architects and facility managers lack visibility into how environmental conditions (like temperature and humidity) impact building performance over time.
    *   **Energy Anomaly Detection Gap:** Facility managers lack automated systems to detect unusual energy consumption patterns, leading to delayed identification of equipment malfunctions, energy waste, and operational inefficiencies.
    *   **Lack of In-Model Simulation:** There is no integrated way to perform environmental simulations or forecasts directly within the Revit environment, making it difficult to assess risks like condensation and energy anomalies.
    *   **Data Traceability:** Enriched BIM models with simulation results and sensor data lack a clear versioning and traceability system, hindering data reliability and long-term analysis.

*   **Data-Driven Functionality:**
    *   **Data Integration:** The tool enables the mapping of BIM elements to environmental sensors and fetches historical time-series data from a TimescaleDB backend.
    *   **Thermal Comfort Simulation:** Complete thermal comfort analysis using PMV/PPD calculations based on ASHRAE 55-2023 standards, providing space-level comfort assessment and performance ranking.
    *   **Energy Anomaly Detection:** Automated detection of unusual energy consumption patterns using statistical methods (z-score analysis, baseline + residual methods) to identify equipment malfunctions, energy waste, and operational inefficiencies.
    *   **Condensation Risk Simulation:** The core data science feature is a simulation model, validated against ISO 13788, that analyzes condensation risk based on temperature and humidity data.
    *   **Soil Analysis:** The tool will incorporate geotechnical (soil) analysis to assess risks related to foundation stability, expanding its risk management capabilities beyond environmental factors.
    *   **Data Visualization:** Simulation results are visualized directly in the Revit model using color-coding, providing an intuitive way to understand the analysis.
    *   **Decentralized Data Export:** The system exports the enriched BIM models, including the underlying data and simulation predictions, to IPFS. This creates an immutable, traceable record of the analysis.
    *   **Future Scope:** The roadmap includes the potential for more advanced predictive models using machine learning, contingent on data availability.

*   **Data Science Project Identity:**
    *   **Clear Positioning:** The project is explicitly positioned as a data science project focused on environmental intelligence and predictive analytics
    *   **Technology Stack:** Python-based data science ecosystem with Marimo notebooks, Pandas/NumPy, Scikit-learn, and visualization tools
    *   **Development Standards:** Comprehensive Cursor Rules system and Memory Bank methodology for consistent development practices
    *   **Documentation:** Enhanced README.md with data science focus, getting started guide, and clear project organization
    *   **AI Persona:** Defined and implemented a "Senior Data Scientist" AI persona to guide development assistance and ensure alignment with project standards and strategic thinking.
