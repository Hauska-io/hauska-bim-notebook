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

*   **Revit Add-in:**
    *   **Language & Framework:** C# targeting .NET Framework 4.8+.
    *   **UI Framework:** WPF (Windows Presentation Foundation).
