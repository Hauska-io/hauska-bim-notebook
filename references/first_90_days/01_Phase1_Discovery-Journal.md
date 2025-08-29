# Phase 1 Discovery: Onboarding Journal

**Objective:** To rapidly understand the business landscape, data infrastructure, and key challenges of the Hauska BIM Cognitive Tool project. This document tracks progress through the "Discovery" phase (first 30 days).

---

## Key Objectives Checklist:
- [ ] **Map the Business:**
  - [ ] Schedule 30-minute interviews with key stakeholders (CEO, Product, Sales, Engineering).
  - [x] Document their primary pain points and "magic wand" wishes. *(Pain points covered in PRD. "Magic wand" wishes still require interviews.)*
  - [x] Understand and document the core business model and KPIs. *(KPIs covered in PRD. Business model implied by PRD/Design Doc.)*

- [ ] **Data Expedition:**
  - [x] Gain access to all relevant data sources (databases, analytics platforms, etc.). *(Identified PostgreSQL/TimescaleDB, S3, IPFS, and specific sensor data files. Access still requires action.)*
  - [x] Perform initial data profiling: assess quality, structure, and accessibility. *(Structure understood from Design Doc ERDs and Decision Matrix. Quality/accessibility still require hands-on work.)*
  - [x] Create a preliminary data dictionary. *(Key features identified below.)*

- [ ] **Identify Low-Hanging Fruit:**
  - [ ] Synthesize interview notes and data discovery.
  - [ ] Identify 1-3 potential "quick win" projects.
  - [ ] Vet projects against criteria: Visible, Valuable, Feasible (within 30 days).

---

## Track 1: Business & Problem Deep Dive

This section documents my understanding of the project's strategic goals and the problems we are trying to solve.

### 1. Core Business Objectives (My Summary)

*(Based on my review of the PRD and Design Document.)*

*   **For the Business:** To create a new market category by enhancing BIM models with environmental intelligence. The key drivers are enabling predictive maintenance (e.g., preventing condensation), improving energy efficiency, and ensuring long-term data traceability and reliability through decentralized storage (IPFS).

*   **For the Users:** To empower architects, BIM managers, and facility managers by bringing complex environmental simulations and data visualization directly into the Revit environment. This simplifies workflows and supports better, data-driven design and maintenance decisions.

*   **Technical Goals:** To build a scalable and modular platform with a clear separation between the Revit add-in and the backend. The architecture is designed to be data-agnostic for future integration with real-time IoT sources and to be secure through the use of AWS and IPFS.

### 2. Stakeholder Interview Notes

*(This section is ready to be filled in after each stakeholder meeting.)*

#### Meeting with [Stakeholder Name, Role]
- **Date:**
- **Key Pain Points:**
- **"Magic Wand" Wish:**
- **Current Data Usage:**
- **Potential Project Ideas:**
- **Key Questions Answered:**
- **Action Items for Me:**


---

## Track 2: Data & Systems Familiarization

This section documents my hands-on exploration of the project's data and technical systems.

### 1. Data Source Analysis: House Temperature Dataset

*   **Source:** [Kaggle: House Temperature Dataset](https://www.kaggle.com/datasets/thanos07/housetemp/data?select=YARD_EMY.csv)
*   **Status:** Explored filenames and confirmed presence of sample data. Next step is hands-on analysis and integration with prototype.
*   **Initial Observations (from documentation):**
    *   The dataset is a static CSV file used for the MVP.
    *   It contains time-series data for temperature and humidity for a 3-bedroom house with a garage.
    *   The PRD notes that this data is generic and not site-specific for beta testers.
    *   **New Observation:** All temperatures and RH values are assumed to be **monthly means** for the condensation simulation (per Decision Matrix).

### 2. The Data Dictionary (Draft v1.0)

*(This is the first draft of the data dictionary. The next step is to populate this table after downloading and inspecting the CSV file, and to refine based on code investigation.)*

| Feature Name | Description | Data Type | Units | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `Date` | Timestamp of the sensor reading | `DateTime` | | | 
| `YARD_EMY` | Sensor reading for Yard (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `OFFC_EMY` | Sensor reading for Office (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `KZNA_EMY` | Sensor reading for Kitchen (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `YPN_EMY` | Sensor reading for Master Bedroom (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `YPN2_EMY` | Sensor reading for Bedroom 2 (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `YPN3_EMY` | Sensor reading for Bedroom 3 (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `bath_EMY` | Sensor reading for Bathroom (e.g., Temperature, Humidity) | `Float` | *(TBD)* | Specific measurement type (Temp/RH) to be confirmed from data. |
| `IsIndoor` | Boolean flag indicating if a sensor is an interior sensor | `Boolean` | | Derived from sensor metadata. |
| `IsExteriorElement` | Boolean flag indicating if a Revit element is an exterior element | `Boolean` | | Derived from Revit element properties. |
| `IsGroundFloor` | Boolean flag indicating if a Revit element is a ground-contact floor element | `Boolean` | | Derived from Revit element properties. |
| `linkedSensorIds` | List of sensor IDs linked to a Revit element | `List<UUID>` | | From client payload. |

### 3. Technical Systems Notes

*   **Database:** The project uses PostgreSQL with the TimescaleDB extension. I have reviewed the ERDs in the Design Document.
*   **ETL Process:** The Design Document's "IoT Data Flow" section describes the ETL process for production, and mentions the MVP uses a static dataset. ETLs are triggered upon project creation to fetch and transform historical sensor data into a standardized schema. *(Specifics of Kaggle CSV ingestion still to be confirmed.)*
*   **Condensation Simulation:** The `Surface Condensation Simulation Rules.pdf` and `Interior-Exterior-Temperature-Decision-Matrix.md` fully detail the formulas, assumptions, and logic for the condensation risk simulation, including how inside/outside temperatures are determined based on sensor availability and element type. *(No longer requires discussion with Tech POC for core logic.)*
