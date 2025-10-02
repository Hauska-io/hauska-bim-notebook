# Questions and Decisions for Revit Integration of Thermal Comfort Zone Report

This document serves as a living decision log for integrating the thermal comfort analysis with the Revit add-in.

## 1. Data Integration

- **Question:** What is the best format for passing the Thermal Comfort Zone report data into Revit? (CSV, JSON, database link, API?)
    - **Decision:** An **API delivering JSON** is the intended method.
    - **Reasoning:** The project structure includes a `hauska-revit-converter-backend` (API server) and a `hauska-revit-converter-addon` (API client), indicating a client-server architecture.

- **Question:** Should we deliver zone-level aggregates (e.g., % hours comfortable) or full time series data?
    - **Decision:** The system will support **both**.
    - **Reasoning:** Aggregates will be used for high-level visualizations (e.g., color-coding a floor plan). Full time-series data will be fetched on-demand when a user requests a detailed view for a specific zone.

- **Question:** How does Revit expect the zone/room IDs to be structured so the data lines up correctly with the 3D model?
    - **Decision:** This is an **open question** that must be answered by the Revit developer.
    - **Reasoning:** The required ID format is dependent on the specific BIM model being used and is not present in the current codebase.

- **Question:** Do you need comfort metrics only (PMV, PPD, flags) or also the raw sensor values (temperature, RH, MRT)?
    - **Decision:** Both will be available. **Metrics** for overviews, and **raw values** for detailed analysis.
    - **Reasoning:** The UI will use high-level metrics for summary views. The raw values will be available on-demand to allow users to diagnose the cause of discomfort in a specific zone.

## 2. Visualization in Revit
- How should the comfort results be shown in Revit? (e.g., color-coded zones, labels, annotation tags, linked schedules)
- Does Revit need the results as a custom parameter, a schedule, or a linked external data source?
- Can we define a traffic-light color scheme (🟢 🟠 🔴) in Revit directly, or should we provide mappings?
- How frequently can these visuals update — manual refresh, or auto-sync with external data?

## 3. Workflow & Automation
- Should this be a one-time data import (static snapshot) or a repeatable pipeline (e.g., re-run comfort analysis monthly and sync results)?
- How will the user interact with this in Revit? (Click on a zone → see comfort report, or see color-coded plan view immediately?)
- Are there performance limitations (file size, number of parameters) we should consider?

## 4. Dependencies & Environment
- Which version of Revit are you working with, and do you use the Revit API, Dynamo scripts, or a custom add-in for integrations?
- Do we need to structure outputs in a way that works with your current toolchain (e.g., Dynamo nodes vs Revit API calls)?
- Are there existing Revit add-ins (Insight, Forge, BIM360) we should align with instead of building custom integration?