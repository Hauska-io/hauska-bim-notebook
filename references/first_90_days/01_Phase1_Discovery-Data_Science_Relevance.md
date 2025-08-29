## Data Science Relevance Checklist for Design Document

This checklist highlights sections of the Design Document that are particularly relevant from a Data Science perspective, aiding in understanding the project's data landscape, modeling principles, and potential areas for contribution.

### High Level Requirements:

*   Ingest structured environmental or IoT data from external sources via REST APIs
*   Validate and normalize incoming data before applying to the model
*   Store and query historical sensor data using a time-series database
*   Link Revit elements to sensor metadata and material definitions
*   Map validated external data to corresponding Revit elements and parameters
*   Run environmental simulations using injected parameters and time-series data
*   Visualize simulation outcomes in Revit via parameter updates, annotations, or overrides
*   Support large-scale projects with thousands of records and multiple sensors
*   Enable responsive performance for simulation, data syncing, and model updates
*   Upload enhanced Revit families and metadata to IPFS and Functionland
*   Generate and manage unique content identifiers (CIDs) for decentralized assets

### Core Platform Principles:

*   Digital Twin Foundation
*   IoT-Driven Modeling
*   In-Model Environmental Simulations
*   Decentralized Asset Management
*   Relational Data Model (Projects, Sensors, Files, Revit Elements, Materials)

### Data Design:

*   Database Structure (PostgreSQL, TimescaleDB, `projects` and `telemetry` schemas)
*   Time-Series Data Storage (Hypertables, ETL processes, retention policies)
*   Metadata Storage (Projects, Sensors, Revit Elements - normalized structure, UUIDs)
*   File Storage and IPFS Integration (AWS S3, IPFS, CID, metadata in PostgreSQL)
*   IoT Data Flow (Ingestion, transformation, storage in telemetry schema)
*   Data Retrieval Patterns (Filtering by sensor ID, time window, aggregations, traversing relationships)
*   Data Integrity and Security (UUIDs, validation rules, secure access)

### Backend Scope (Missing Components - highly relevant for future data science work):

*   Simulation history persistence
*   Simulation replay use case
*   Orbiter/Flagship Integration (for tracking CIDs and metadata of data science outputs)

## Data Science Relevance Checklist for PRD Document

This checklist highlights sections of the PRD Document that are particularly relevant from a Data Science perspective, aiding in understanding the project's data landscape, modeling principles, and potential areas for contribution.

#### Why? (Objective):
*   Enhance Revit BIM models with contextual environmental intelligence.
*   Allow early detection of risks (like condensation).
*   Ensuring long-term traceability through decentralized storage (IPFS).
*   Supports goals of predictive maintenance, energy efficiency, and data reliability.
*   Enable architects, facility managers, and BIM specialists to detect potential risks on building elements, visualize historical environmental data (like temperature and humidity), and export enriched BIM models with cognitive metadata to IPFS.

#### How do we measure success?:
*   Successfully export BIM models with metadata and analysis results to IPFS.
*   Clear condensation risk visualization in Revit.
*   % of selected BIM elements that return a valid simulation result (“OK” or “Risk”) | ≥ 95% | Ensures technical robustness of the core logic.
*   Average backend response time for historical data queries | ≤ 30s | Ensures usability and prevents user frustration.
*   IPFS size per model | Must be monitored to avoid excessive size (<800MB).

#### Problems we are solving:
*   Lack of visibility into how environmental conditions impact buildings.
*   No way to do simulations and forecasts inside Revit.
*   No versioning or traceability for enriched BIM models.

#### Solution:
*   Fetch historical data from a backend (TimescaleDB).
*   Simulate condensation risk using temperature and humidity data.
*   Export enriched BIM models to IPFS, including metadata and predictions.
*   Predictive models for environmental data using machine learning (postponed due to lack of data).

#### Product Flow (Customer Journey):
*   Fetches historical data from the backend.
*   Runs basic condensation risk simulation.
*   Exports the model with metadata and predictions to IPFS.

#### User Story Mapping:
*   Retrieve Historical Data (High)
*   Run Condensation Simulation (High)
*   Visualize Insights in Revit (High)
*   Export Enriched Model to IPFS (High)
*   As a user, I want data to load fast even for many sensors. (Medium - performance of data pipelines)
*   As a user, I want to understand why an element is marked as risky. (Medium - model interpretability)
*   As a user, I want to retrieve the CID and verify metadata remotely. (Medium - data traceability)

#### Requirements and constraints for Beta Program:
*   Limited Data Coverage (Static dataset, generic data) - important context for data science work.
*   No Real Digital Twin IoT Integration - important context.

#### Requirements for Production Release:
*   Authentication & Authorization (Data security, access control for data)
*   Public/Non-Site-Specific Data Flow (New data sources, ETLs)
*   Interactive Data Selection (LLM-based UX for data/simulation selection)
*   IPFS Integration Gaps (Orbiter integration, metadata/CID tracking) - crucial for data science output traceability.
*   IoT Sensor Integration (Connect to Digital Twin platforms, develop ETLs) - core data ingestion.
*   Support for Public Data APIs (NOAA, OpenWeather, USGS, FEMA/ESRI) - new data sources.
*   Simulation Types (Targeted) (Condensation risk, thermal performance, energy loss, hurricane/wind risk, soil settling risk) - future data science models.
*   Optional: LLM-Based UX Layer (AI assistant for API calls and data pulls) - advanced data science/MLOps.

#### Dependencies:
*   Backend: NestJS, AWS Fargate, TimescaleDB, MongoDB. (Technical stack for data storage and processing)
*   Partner Support (APIs, Partnerships): Functionland API, Magma, Orbiter (External data/storage integrations)

#### Monitoring:
*   Backend logs (Data from logs for monitoring data pipelines and model performance)
*   IPFS upload Lambda logs (Monitoring data export)

## Data Science Relevance Checklist for User Manual Document

This checklist highlights sections of the User Manual Document that are particularly relevant from a Data Science perspective, aiding in understanding the project's data landscape, modeling principles, and potential areas for contribution.

*   **Revit Model Requirements:**
    *   Details about physical IoT sensors as family instances and their use as anchors for sensor mapping.
    *   Mention of the *House Temperature Dataset* for the MVP phase, indicating a specific data source.

*   **Project Page:**
    *   **Project Setup:** Initiation of the ETL process for historical sensor data import upon project creation.
    *   **Mapping Sensors:** Retrieval of available sensors, mapping to Revit family instances, and creation of "SensorId" shared parameters.

*   **Enhance Model Page:**
    *   **Fetch IoT Data:** Pulling sensor mappings and values from the backend to ensure the latest environmental data is associated.
    *   **Select Categories:** Filtering data by Revit element categories for backend processing.
    *   **Apply Material Overrides (Optional):** Overriding physical/thermal properties for simulation, highlighting data requirements for materials.
    *   **Enhance the Model:** Association of IoT data with Revit elements, storage of material relationships/override rules in the backend, and preparing the model for simulation.
    *   **Create Cognitive Parameters (Optional):** Creation of shared parameters for visualization and analysis, involving feature engineering (last and average sensor readings).

*   **Analyze Page:**
    *   **View Sensor Data:** Listing available sensors, highlighting influenced Revit elements, and displaying time-series graphs of historical data (humidity, temperature, pressure) with filtering options (measurement type, date range).
    *   **Simulations:**
        *   **Available Simulations:** Focus on "Surface Condensation Risk Analysis" based on temperature and humidity data, including required measurements and filtering by ISO 13788 specifications.
        *   **Configure and Run a Simulation:** Defining time windows for analysis, setting model parameters (Critical Surface Humidity, External Surface Resistance), and backend processing of historical sensor data for evaluation.
        *   **Simulation History:** Mention of simulation results stored by session.
        *   **Visualization of Simulation Results:** Application of color-coded overrides, creation of dedicated 3D views and shared parameters for results, and graphical summaries (Risk Distribution, Temperature Analysis, U-Value Analysis, Safety Analysis).

*   **IPFS Upload Page:**
    *   **Uploading Documents:** Inclusion of "Model Metadata" and "Simulation Reports" as data outputs.
    *   **Upload History:** Tracking CID for data traceability and manual refresh for synchronization.
    *   **Downloading Documents:** Retrieval of files from IPFS using CID.

## Data Science Relevance Checklist for Surface Condensation Simulation Rules

This checklist highlights sections of the "Surface Condensation Simulation Rules" document that are particularly relevant from a Data Science perspective, aiding in understanding the core simulation model, its inputs, outputs, and limitations.

*   **Objective:**
    *   The goal of the simulation: estimating surface condensation risk to prevent mold growth or material deterioration. This defines the problem the data science model addresses.

*   **Concepts (Glossary):**
    *   **Dew Point (θd):** Fundamental concept for condensation calculation.
    *   **Surface Condensation:** Definition of the phenomenon and how risk is identified (comparing surface temperature against a critical surface humidity threshold).
    *   **Critical Surface Humidity (φ_si,cr):** A key parameter/threshold for the model (default 0.80).
    *   **Temperature Factor at the Internal Surface (f_Rsi):** A calculated metric indicating thermal behavior.
    *   **Minimum Acceptable Surface Temperature (θ_si, min):** A calculated metric for mold growth prevention.

*   **Assumptions and Limitations:**
    *   **Model Scope:** Does not calculate interstitial condensation or explicitly consider localized high-risk mold zones (potential future enhancements).
    *   **Data Assumptions:** Assumes moisture transfer by vapor diffusion only; uses steady-state, monthly mean values for evaluation.
    *   **Granularity:** Evaluation is performed per element, not per face.
    *   **Data Requirements:** Every Revit element needs at least one linked sensor record, requiring both internal and external values for ISO-13788 calculation.
    *   **Applicability:** Applies only to flat, layered building elements (walls, floors, roofs, ceilings).
    *   **Time-Series Limitation:** Simulation is a "snapshot," not cumulative; does not include time-of-exposure or "mould-index" accumulation (a significant limitation for time-series analysis, indicating future data science work).

*   **Eligible Revit Categories:**
    *   Lists the specific building element categories (Walls, Floors, Roofs, Ceilings) that the simulation applies to.

*   **Required Parameters:**
    *   **Sensor Inputs (IoT):** Ambient air temperature (θ) and Relative humidity (φ) are direct inputs from IoT data.
    *   **From Building Element (Revit Element):** Layer thickness (d).
    *   **From Material Properties:** Thermal conductivity (λ).
    *   **Calculated Parameters:** Thermal resistance (R) and U-value (U), including their calculation formulas.
    *   **Assumed Constants:** Critical Surface Humidity (φ_si, cr) and External surface resistance (R_se).

*   **Calculation Steps (per ISO 13788 §5.3):**
    *   This entire section is highly relevant as it provides the explicit mathematical formulas and step-by-step process of the condensation risk simulation model. This is the core algorithm.

*   **Results Classification:**
    *   Defines the model's output categories: Safe, At Risk, or Near Threshold.
    *   Explains the "margin to failure" calculation.
    *   Outlines the classification thresholds for each risk level.
    *   Describes the visual output (color-coded elements in Revit).

*   **Example – Exterior Wall:**
    *   Provides a concrete example with input values and expected outputs, useful for model validation and understanding.

*   **Step-by-step calculation:**
    *   Offers a numerical walkthrough of the formulas, crucial for understanding the model's mechanics and for debugging/validation.

*   **References:**
    *   **ISO 13788:2012:** The foundational standard for the simulation, essential for understanding the theoretical basis and for any future model improvements or validations.

## Data Science Relevance Checklist for Interior-Exterior-Temperature-Decision-Matrix

This document is critically important as it defines the business logic and rule-based model for data preprocessing and feature engineering required before the main condensation simulation can run.

*   **Required Engineered Features:**
    *   The document specifies the exact boolean flags (`IsIndoor`, `IsExteriorElement`, `IsGroundFloor`) that must be extracted or engineered from the source BIM and sensor data. These are the primary inputs to the decision logic.

*   **Core Logic - A Rule-Based Model:**
    *   The matrix itself is a rule-based model for handling data availability and imputing missing values for the simulation's core temperature inputs (θ_i and θ_e).
    *   **Data Aggregation:** It defines the use of `min()` and `max()` aggregations (e.g., "Warmest Interior," "Coldest Exterior").
    *   **Complex Data Imputation:** It specifies advanced imputation rules, such as using a *project-level* aggregation ("coldest exterior sensor in project") when element-specific data is missing (Case 4).
    *   **Feature Generation:** It includes rules for creating artificial data points, such as subtracting 6°C from the inside temperature to estimate a ground temperature (Case 1).
    *   **Default Value Imputation:** It defines the use of hardcoded default values (e.g., 20°C) when primary data is unavailable (Case 5).
    *   **Data Validation / Failure Conditions:** It explicitly defines the conditions under which a simulation should be skipped due to insufficient data (Case 6).

*   **Key Data Assumption:**
    *   The note that all calculations are based on **monthly means** is a foundational assumption. It dictates that the first step in the data pipeline must be to aggregate raw time-series data into monthly averages before this logic can be applied.