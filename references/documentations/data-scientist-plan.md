# Hauska BIM Cognitive Tool - Documentation Strategy

## 1. Introduction

This document outlines the official documentation strategy for the Hauska BIM Cognitive Tool. A comprehensive approach to documentation is critical for project maintainability, scalability, and efficient onboarding of new team members. Our strategy is built on four key pillars, ensuring that information is accessible, accurate, and serves the needs of everyone from developers to data scientists and project managers.

---

## 2. Pillar 1: The Project Hub (Single Source of Truth)

This is the high-level entry point for anyone wanting to understand the project's goals and context.

*   **Location:** A centralized Wiki (e.g., Confluence, Notion, or a GitHub Wiki).
*   **Key Content:**
    *   **Project Vision & Roadmap:** A summary of the PRD, outlining the "why" behind the project and the goals for upcoming milestones.
    *   **Key Contacts & Roles:** A list of points of contact for the Backend, Revit, Product, and other key areas.
    *   **Glossary of Terms:** A dictionary of project-specific and technical terms (e.g., `Cognitive BIM`, `Digital Twin`, `CID`, `Hypertable`).

---

## 3. Pillar 2: Technical & Architectural Documentation

This pillar covers the "what" and "how" of the system's design and implementation.

*   **Location:** The project Wiki for diagrams and design principles; `README.md` files within each code repository for implementation specifics.
*   **Key Content:**
    *   **Architecture Diagrams:** Up-to-date diagrams for the overall infrastructure, backend services, and Revit add-in.
    *   **Database Schema:** The ERDs should be stored in the Wiki, supplemented by a **Data Dictionary** for the main PostgreSQL tables.
    *   **API Documentation:** All REST API endpoints must be documented using **Swagger UI**. This documentation should be updated before any new endpoint is merged into the main branch.
    *   **Code Documentation:** Code should follow standard documentation practices for its respective language (e.g., JSDoc for TypeScript, C# XML comments) to explain the purpose of key functions and classes.

---

## 4. Pillar 3: Data Science Documentation

This is the definitive resource for all data-related aspects of the project, to be maintained by the data science team.

*   **Location:** A dedicated "Data Science" section in the project Wiki.
*   **Key Content:**
    1.  **Data Source Dictionary:** A detailed registry of every data source used. Each entry must include:
        *   **Source:** Origin of the data (e.g., link to API docs, Kaggle page).
        *   **Features:** A detailed breakdown of each column/feature.
        *   **Description:** What the feature represents.
        *   **Data Type:** (e.g., float, integer, timestamp).
        *   **Units:** (e.g., °C, %, m²K/W).
        *   **Notes:** Comments on data quality, known issues, etc.

    2.  **Experiment & Model Log:** A registry of every simulation and model developed. Each entry must include:
        *   **Objective/Hypothesis:** The question the model is designed to answer.
        *   **Methodology:** A description of the approach and algorithms used.
        *   **Dataset Used:** The specific version of the dataset used.
        *   **Results:** Key metrics and summary of findings.
        *   **Link to Code:** A link to the relevant notebook or script in the repository.

    3.  **Jupyter Notebooks Best Practices:** Notebooks should be treated as self-contained reports. They must be well-structured with Markdown cells to explain the workflow, analysis, and conclusions.

---

## 5. Pillar 4: How-To Guides & Operational Manuals

This section provides practical, step-by-step instructions for common tasks.

*   **Location:** The project Wiki.
*   **Key Content:**
    *   **Developer Setup Guide:** Instructions for setting up a local development environment.
    *   **Onboarding Checklist:** A checklist for new team members to get access to all necessary tools and resources.
    *   **Deployment Process:** A guide on how new code is tested and deployed to production.

---

## 6. Action Plan for New Data Scientists

To ensure this documentation is put into practice, new data scientists are encouraged to contribute as part of their onboarding.

*   **Your First Contribution:**
    *   **Task:** Create and maintain the **Data Dictionary** for the project's data sources.
    *   **First Step:** Begin by creating a detailed dictionary for the initial `House Temperature Dataset` from Kaggle. This will serve as the template for all future data sources.
