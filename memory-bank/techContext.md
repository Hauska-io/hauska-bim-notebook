# Tech Context

This document outlines the technologies, development environment, and technical constraints for the project.

*   **Data Stack & Backend:**
    *   **Backend Framework:** NestJS (TypeScript)
    *   **Databases:**
        *   PostgreSQL with TimescaleDB for time-series data.
        *   MongoDB for metadata.
    *   **Infrastructure:** The backend is deployed on AWS using a combination of services including Fargate for container orchestration, S3 for file storage, Lambda for asynchronous processing, and SQS for message queuing.

*   **Data Science Tooling:**
    *   **Notebooks:** Marimo is the chosen reactive notebook for Python-based data science tasks, including exploratory data analysis, modeling, and reporting.
    *   **Development Environment:** Conda environment with `environment.yml` for dependency management
    *   **Project Configuration:** `pyproject.toml` for Python package metadata and build configuration
    *   **Code Quality:** Black (formatting), Flake8 (linting), isort (import sorting)
    *   **Development Guidelines:** Cursor Rules system for context-aware development guidance
    *   **AI Persona:** Integrated "Senior Data Scientist" AI persona for enhanced development guidance and strategic alignment.

*   **Energy Anomaly Detection Technical Requirements:**
    *   **Data Sources:** Energy consumption streams (kWh/kW per meter/space) from IoT pipeline/TimescaleDB, environmental context (outdoor temperature, occupancy proxies, calendar time-of-day/week)
    *   **Data Quality Gates:** ≥30 days of continuous data per meter/space (≤10% gaps after resampling), units validated (all kWh/kW standardized)
    *   **Data Preconditions Gate:** Energy consumption streams ≥30 days per meter/space, missing data rate ≤10% after resampling, units confirmed (all kWh/kW), timestamps standardized to ISO-8601, sensor IDs mapped to project element IDs
    *   **Anomaly Detection Methods:** Baseline + residual method (expected = rolling mean or regression on OAT), z-score computation and flagging (`safe / near / risk` classification)
    *   **Schema Requirements:** Standardized schema `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class}` for consistent data structure
    *   **Export Requirements:** JSON + CSV exports aligned with schema, Marimo dashboard with tables and anomaly trend plots, export buttons for CSV/JSON
    *   **Traceability:** Run history logging (`run_id`, assumption_pack_version, data_path_version) for complete audit trail
    *   **Research Dependencies:** ASHRAE EUI standards, Building Data Genome methodologies, rolling window analysis techniques
    *   **Assumption Pack Versioning:** Lock baseline method, z-score threshold, rolling window length, missingness strategy with `assumption_pack_version` for complete traceability
    *   **Promote-to-Revit Requirements:** Schema v1 frozen and documented, sample JSON and CSV payloads generated, results validated for at least 3 spaces/meters, classification mapping defined (`safe`, `near`, `risk`), run history logging enabled (`run_id`, versions), backlog tickets created (Revit importer, parameter bindings, color rules, UI panel)

*   **Revit Add-in:**
    *   **Language & Framework:** C# targeting .NET Framework 4.8+.
    *   **UI Framework:** WPF (Windows Presentation Foundation).
