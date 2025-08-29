# Active Context

This document tracks the current state of work. It serves as a snapshot of ongoing activities, recent decisions, and immediate next steps.

*   **Current Data Science Focus:** Implement Phase 2 of the newly-ratified data science strategy: building an interpretable classical machine learning model (e.g., XGBoost) to serve as the primary ML baseline.

*   **Recent Changes:**
    *   **DS Strategy Refined:** The data science strategy has been updated to a 3-phase approach (Physics -> Classical ML -> PIML) to prioritize faster time-to-value and establish a robust ML baseline before investing in more complex models. The strategy document has been updated.
    *   **Initial EDA Notebook Created:** A notebook was created for initial data validation. This will now serve as the foundation for the Phase 2 modeling work.
    *   **Canonical Data Dictionary Completed:** A comprehensive data dictionary is available.
    *   **Simulation Logic Validated (Task 1.1 Complete):** The ISO 13788 simulation is our physics baseline.

*   **Immediate Next Steps:**
    1.  **Begin Phase 2: Classical ML Model.** This involves adapting the existing EDA notebook to engineer features (ΔT, safety margin, etc.) and train a baseline XGBoost model to predict real-world sensor values.
    2.  **Update Kickoff Scripts:** Synchronize `kickoff_script.md` with `kickoff_script_condensed.md`.
    3.  **Explore the Revit Add-in:** Install and run the existing add-in to gain context for future feature development.
