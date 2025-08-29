# Hauska Cognitive BIM Add-in \[PRD\]

| Title/Initiative | Cognitive BIM Add-in |
| :---- | :---- |
| **Date & Version** | July 18th, 2025 – v1.0 |
| **Product \- Point of Contact (POC)** | Fermín Zurzolo |
| **Design POC** | \- |
| **Tech POC** | Julio Polo (Revit), Iván Mendez (Backend), Oscar Gonzalez (Cto) |
| **Marketing POC** | \- |

## 

## Why? (Objective)

1. **For business:**  
   To **enhance Revit BIM models with contextual environmental intelligence** and allow early detection of risks (like condensation), while also ensuring **long-term traceability** through decentralized storage (IPFS).  
   This supports goals of **predictive maintenance**, **energy efficiency**, and **data reliability**.  
2. **For users:**  
   Enable architects, facility managers, and BIM specialists to detect potential risks on building elements, visualize historical environmental data (like temperature and humidity), and export enriched BIM models with cognitive metadata to IPFS.

## How do we measure success?

**Associated OKRs:**

* Complete Phase 4 with a fully functional end-to-end demo.  
* Successfully export BIM models with metadata and analysis results to IPFS.  
* Clear condensation risk visualization in Revit

**Success Metrics:**

| Metric | Goal | Why it matters |
| :---- | :---- | :---- |
| ✅ % of users who complete the full cognitive flow (mapping → simulation → export) | ≥ 80% | Tracks overall success of the product’s main use case. |
| ✅ % of selected BIM elements that return a valid simulation result (“OK” or “Risk”) | ≥ 95% | Ensures technical robustness of the core logic. |
| ✅ Average backend response time for historical data queries | ≤ 30s | Ensures usability and prevents user frustration. |

**Guardrail Metrics:**

| Metric | Target |
| :---- | :---- |
| Revit performance impact (memory/CPU usage) | \< 15% |
| Average model open/save time | No change |
| API latency | \<1m per request |
| IPFS size per model | Must be monitored to avoid excessive size (\<800MB) |

## Who are the users

**User Personas:**

* Architects and BIM Managers working on sustainable building projects.  
* Facility managers seeking predictive insights.  
* Technicians inspecting building conditions based on BIM models.

**Problems we are solving**

* Lack of visibility into how environmental conditions impact buildings.  
* No way to do simulations and forecasts inside Revit.  
* No versioning or traceability for enriched BIM models.

**How do we know these problems exist:**

* Internal team experience with digital twins and BIM.  
* Growing market trend for cognitive/digital twin solutions in AEC.

## Solution

**Brief of the solution:**

A Revit add-in that allows users to:

* Read and map BIM elements with environmental sensors.  
* Fetch historical data from a backend (TimescaleDB).  
* Simulate condensation risk using temperature and humidity data.  
* Visualize results in Revit with color coding (green, yellow, red).  
* Export enriched BIM models to IPFS, including metadata and predictions.

**Other alternatives are considered with prioritization metrics.**

* Predictive models for environmental data using machine learning (postponed due to lack of data).

## Product Flow (Details of the feature/product):

**Customer Journey:**

1. The user installs the add-in in Revit.  
2. Links or creates a Hauska backend project and associates it with the model.  
3. Maps BIM elements to sensors (ElementId ↔ SensorId).  
4. Fetches historical data from the backend.  
5. Runs basic condensation risk simulation.  
6. Views results in Revit (element color highlighting).  
7. Exports the model with metadata and predictions to IPFS.

For more details in the user flow and instructions check **[Hauska BIM Cognitive Tool - User Manual](https://docs.google.com/document/d/1LL5qGGtMbLUaeJWOo2mi39bv7KR104dmbrMcMiwKp0w/edit?usp=sharing)**

**User Story Mapping (Abbreviated summary, for context purpose):**

| Goal (Epic) | User Story | Priority |
| ----- | ----- | ----- |
| Install and Setup Add-in | As a user, I want to install the add-in easily so I can start using it without technical help. | High |
|  | As a user, I want to connect my model to the backend and IPFS so I can fetch and export data. | High |
| Map BIM Elements to Sensors | As a BIM user, I want to map each element to its sensor so I can link physical data to my model. | High |
|  | As a BIM user, I want to validate mappings visually so I can ensure accuracy. | Medium |
| Retrieve Historical Data | As a user, I want to see historical temperature and humidity so I can understand building behavior. | High |
|  | As a user, I want data to load fast even for many sensors. | Medium |
| Run Condensation Simulation | As a user, I want to simulate condensation risk so I can detect potential issues early. | High |
|  | As a user, I want to understand why an element is marked as risky. | Medium |
| Visualize Insights in Revit | As a user, I want to see color-coded elements in Revit so I can act based on risk level. | High |
|  | As a user, I want to toggle visualization on/off. | Medium |
| Export Enriched Model to IPFS | As a user, I want to export my model with cognitive data to IPFS so I can ensure traceability. | High |
|  | As a user, I want to retrieve the CID and verify metadata remotely. | Medium |

## 

## MVP Timeline:

| Task | MVP Deliverable |
| :---- | :---- |
| Development starts | 04/07/2025 |
| Prototype testing | 07/14/2025 |
| Design ready | 07/18/2025 |
| Beta Launch | 07/18/2025 |

## 

## 

## 

## **Requirements and constraints for Beta Program**

#### **User Requirements (included in the MVP)**

1. **Operational Beta Environment**  
   * A production environment is already deployed and fully operational for Beta testers.  
   * The provided installer is already connected to the production backend environment.  
   * This ensures consistent end-to-end testing of mapping, simulation, and export features.  
2. **Limited Data Coverage**  
   * All projects created in the backend during this phase are connected to a shared, [curated dataset](https://www.kaggle.com/datasets/thanos07/housetemp/data?select=YARD_EMY.csv) of temperature and humidity.  
   * Beta testers should use models that align with the dataset’s spatial coverage (3 bedroom house with garage).  
   * Users will not see real historical sensor data from their specific project or site.  
3. **Simulation Constraints**  
   * Only condensation risk simulation is currently supported.  
   * Other simulations (e.g., energy, wind, structural) are not yet available.  
4. **Expectation Management**  
   * Users should be informed that current environmental data is generic, not site-specific.  
   * The system is in a testing state and feedback is expected.

#### **Technical Requirements**

1. **No Real Digital Twin IoT Integration**  
   * The backend is not yet connected to a Digital Twin platform or IoT sensor provider.  
   * Simulations use static datasets hosted internally.

## **Requirements for Production Release**

#### **User Requirements**

1. **Authentication & Authorization**  
   * The Hauska backend must support user login, project-level permissions, and role management (e.g., Viewer, Editor, Admin).  
2. **Public/Non-Site-Specific Data Flow**  
   * Allow users to select geographic areas or building types to pull generalized weather and climate data.  
   * Support multiple data sources: NOAA, ECMWF, OpenWeather, etc.  
3. **Interactive Data Selection**  
   * Optional: Let users define desired simulations and receive suggestions on data available through an AI/LLM chat interface.

#### **Technical Requirements** 

1. **IPFS Integration Gaps**  
   * No current integration with the Orbiter platform.  
   * IPFS uploads are hosted only in Functionland.  
   * Metadata and CIDs are not yet tracked or linked within Orbiter/Flagship.  
2. **Autodesk App Store Compliance**  
   * Full documentation (including install instructions and feature descriptions).  
   * Signed installer (MSI or EXE) with versioning and upgrade support.  
   * Functional testing in Revit 2024 sandbox environment.  
   * Proper manifest (`.addin`) file configuration.  
   * Licensing strategy defined (free, trial, or paid).  
   * App store authentication and license validation, if applicable.  
   * Screenshots, icon assets, and video walkthroughs as part of listing.  
3. **IoT Sensor Integration**  
   * Connect to Digital Twin platforms for site-specific historical IoT data.  
   * Develop ETLs for each integration for conversion to our standardized data model for IoT readings.  
4. **Support for Public Data APIs**  
   * NOAA NCEI for historical and forecast weather data  
   * OpenWeather API for city-level data  
   * USGS or national geological services for soil data  
   * FEMA or ESRI layers for hurricane/flood risk zones  
5. **Dual Data Flow Support**  
   * Update backend architecture to route data queries:  
     * If real IoT data exists → Use sensor feed  
     * Else → Use public datasets based on geolocation  
6. **Simulation Types (Targeted)**  
   * Additional types of environmental or structural analysis may be supported in the future, such as:  
     * Condensation risk and thermal performance (e.g., via NOAA NCEI temperature, humidity, and dew point data)  
     * Energy loss simulation (e.g., via DOE/ASHRAE data)  
     * Hurricane/wind risk (e.g., via FEMA or wind model data)  
     * Soil settling risk (e.g., via USGS or geological datasets)  
   * To enable future support, we must first define the types of simulations we intend to support. This will drive selection and integration of the appropriate APIs and data sources.  
7. **Multi-Version Revit Support**  
   * Ensure compatibility for Revit 2023, 2024 (NET Framework 4.7), and 2025-2026 (.NET Core 8).  
   * Maintain separate builds or DLL configurations as needed.  
   * Validate installation and functionality across supported versions.  
8. **Optional: LLM-Based UX Layer**  
   * An AI assistant could query desired outcomes ("I want to simulate hurricane risk")  
   * Translate that into relevant API calls and data pulls automatically

## **Dependencies:**

**Infrastructure:**

Backend: NestJS, AWS Fargate, TimescaleDB, MongoDB.

**Budget approvals:**

Covered under the Hauska–Shokworks agreement.

**Partner Support (APIs, Partnerships):**

Functionland API, Magma, Orbiter

**Internal Dependencies (Tech, Design, Other Teams):**

Coordination across teams for testing, export, and edge case handling

## **Related documents:**

1. Design Document: [Hauska BIM Cognitive Tool - Design Document](https://docs.google.com/document/d/1rwRYkWR-l9Gng6zIwCr5WKNrZEmPEo7gUA35LOh_qiA/edit?usp=sharing)  
2. User Manual: [Hauska BIM Cognitive Tool - User Manual](https://docs.google.com/document/d/1LL5qGGtMbLUaeJWOo2mi39bv7KR104dmbrMcMiwKp0w/edit?usp=sharing)  
3. Condensation Simulation Rules: [Surface Condensation Simulation Rules](https://docs.google.com/document/d/18i66gkLowb28vk-YPUM93QKDe2ihZ6uZ09mVrq08HeE/edit?tab=t.dz1uoe7ngewf#heading=h.y05w8iifnzh4)

