# Active Context

This document tracks the current state of work. It serves as a snapshot of ongoing activities, recent decisions, and immediate next steps.

*   **Current Data Science Focus:** Data acquisition. The primary goal is to develop a new ETL pipeline to integrate a public data API (e.g., NOAA or OpenWeather), as we will not be using the static MVP dataset for modeling.

*   **Recent Changes:**
    *   **Strategic Pivot:** Decided against using the MVP dataset for modeling. The project's immediate priority has shifted from ML model development to data acquisition.
    *   **ETL Pattern Documented:** Created the `ETL_Integration_Pattern.md` document, which includes a checklist and key questions for developers, to guide the new integration work.
    *   **DS Strategy Refined:** The long-term data science strategy remains a 3-phase approach, but Phase 2 (Classical ML Model) is now blocked by the need for a real-world dataset.

*   **Immediate Next Steps:**
    1.  **Begin Public API ETL Development.** The primary task is to select a public API and implement the new ETL pipeline, following the guide in `references/documentations/ETL_Integration_Pattern.md`.
    2.  **Update Kickoff Scripts:** Synchronize `kickoff_script.md` with `kickoff_script_condensed.md`.
    3.  **Explore the Revit Add-in:** Install and run the existing add-in to gain context for future feature development.