# Progress

This document tracks the project's progress, detailing what is working, what is left to build, and any known issues.

*   **What Works:**
    *   **IoT Data Contract Drafted:** A V1 data contract (`IoT_Ingestion_Data_Contract_v1.md`) has been created to define the schema for the real-time ingestion API.
    *   **Real-Time ETL Plan Defined:** A plan outlining the architecture and evidence for the real-time upgrade is documented in `ETL_Real-Time_Upgrade_Plan.md`.
    *   **ETL Integration Pattern Documented:** A guide for adding new ETL integrations has been created.
    *   **Refined Data Science Strategy:** The project follows a robust, 3-phase data science strategy (Physics -> Classical ML -> PIML).
    *   **Simulation Logic Validated:** The core condensation risk simulation (ISO 13788) serves as our Phase 1 physics baseline.
    *   **Initial Data Validation Notebook Created:** A Marimo notebook is in place for data loading and initial analysis.
    *   **Canonical Data Dictionary Created:** A comprehensive data dictionary for the simulation is available.
    *   **Data Ingestion:** The system can successfully ingest and process a static time-series dataset (House Temperature Dataset) for use in simulations.
    *   **End-to-End Workflow:** The core data workflow (data mapping, simulation, and export to IPFS) is functional for beta testing.
    *   **Project Documentation:** Comprehensive README.md with data science focus, getting started guide, and project organization.
    *   **Development Guidelines:** Cursor Rules system implemented across all project directories.
    *   **Memory Bank System:** Complete documentation methodology established.
    *   **AI Persona:** A "Senior Data Scientist" AI persona has been defined and implemented.
    *   **Database Schema Documentation:** The core database schema has been documented.
    *   **Telemetry Schema Documentation:** The Telemetry Schema (IoT Data) has been documented.
    *   **Data Science Relevance Checklist Documented:** A checklist of data science relevant sections has been created.
    *   **Strategic Questions Merged into Q&A Checklist:** Strategic questions for stakeholder alignment have been merged.
    *   **Soil Analysis Feasibility Study:** Created a comprehensive feasibility document and kick-off meeting materials.

*   **What's Left to Build (from a Data Science perspective):**
    *   **Soil Analysis Feature (In Progress):** The immediate task is to develop a baseline model for soil analysis.
    *   **Real-time IoT Pipeline (On Hold):** This is de-prioritized pending the completion of the Soil Analysis MVP.
    *   **Public Data API Integration:** This will follow the implementation of the IoT pipeline.
    *   **Phase 2: Classical ML Model (Blocked):** This is blocked pending the acquisition of a real-world dataset from the new real-time pipeline.
    *   **Phase 3: Hybrid PIML Model:** (Future Goal) Develop an advanced PIML model, contingent on the performance and business case established in Phase 2.
    *   **Expanded Simulation Capabilities:** The platform is designed to support other types of simulations (e.g., energy, wind), which are yet to be implemented.
    *   **Data Quality Strategy:** A comprehensive strategy for data validation, cleaning, and handling missing values for real-world data streams needs to be formalized.
    *   **Simulation History Persistence & Replay:** Mechanisms for storing and replaying simulation runs for reproducibility and analysis.
    *   **Data Traceability (IPFS/Orbiter for Data Science Outputs):** Full integration with Orbiter/Flagship for tracking CIDs and metadata of data science outputs).
    *   **Interactive Data Selection (LLM-based UX):** (Optional) Development of an AI assistant for data selection.

*   **Current Status:**
    *   The project is in the **Beta testing phase**.
    *   The **Data Science Plan** is now focused on the **Soil Analysis feature**.
    *   The focus has shifted from the IoT data pipeline to delivering the Soil Analysis MVP.

*   **Known Issues & Limitations:**
    *   **No Real-World Dataset:** The project currently lacks a real-world dataset for modeling, which has prompted the development of a new public API ETL.
    *   **Static Dataset:** The decision has been made to not use the existing static dataset for modeling.
    *   **Limited Simulation Scope:** The only available analysis is the condensation risk simulation.
    *   **Generic Data:** The environmental data used is generic and not site-specific, which is a key limitation for the accuracy of the analysis in real-world scenarios.