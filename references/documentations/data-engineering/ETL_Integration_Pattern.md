# ETL Integration Pattern for New Data Providers

## 1. Objective

This document outlines the standard pattern for creating a new ETL (Extract, Transform, Load) pipeline for a new data provider. It is based on the analysis of the existing implementation for "Provider A".

## 2. Core Components

*   **Controller:** `path/to/controller.ts` - Handles the initial API request.
*   **Module:** `path/to/module.ts` - Wires all the dependencies together.
*   **Use Cases (Services):**
    *   **Extract:** `path/to/extract_service.ts` - Logic for fetching raw data.
    *   **Transform:** `path/to/transform_service.ts` - Logic for converting data to the standard model.
    *   **Load:** `path/to/load_service.ts` - Logic for saving data to the database.
*   **Target Entity:** `path/to/entity.ts` - The final database schema for the standardized data.

## 3. End-to-End Data Flow

*(Describe the step-by-step process here. For example:)*
1.  An API call hits the `provider-b.controller.ts`.
2.  The controller invokes the `run-etl-in-background.use-case.ts`.
3.  The use case first calls the `in-csv.repository.ts` to **extract** the data...
4.  ...then it calls the `transform-data.use-case.ts` to **transform** it...
5.  ...finally, it uses the `postgres-project.repository.ts` to **load** the data into the database.

## 4. How to Create a New ETL Integration

*(A checklist for a future developer, based on your findings.)*
- [ ] Identify original developers by checking `git log` for the `hauska-revit-converter-backend` directory to ask clarifying questions if needed.
- [ ] Create a new controller under `src/context/etl/infrastructure/http/`.
- [ ] Implement a new repository for the specific data source.
- [ ] Add the new components to the `etl.module.ts`.
- [ ] ...etc.

## 5. Key Questions for Original Developers

Before starting a new integration, consider asking the original developers the following questions to ensure alignment and leverage existing patterns:

### Adding a New API-Based Provider
1.  We've drafted a proposal for the new real-time IoT pipeline (in `ETL_Real-Time_Upgrade_Plan.md`). Our proposed architecture is a standard serverless pattern on AWS using **API Gateway, SQS, and a Lambda processor**. Does this align with the project's architectural standards? Are there any existing CloudFormation templates, CDK constructs, or other infrastructure patterns we should be leveraging instead?
2.  The current `in-csv.repository.ts` reads from a file. What is the recommended approach for a repository that needs to call an external web API? Should it manage API keys, rate-limiting, and pagination?
3.  Are there any shared services (for HTTP requests, for example) that we should be using for these new API calls?

### High-Level Architecture
4.  What was the main design philosophy behind the current ETL structure (e.g., separating use cases for `ingest`, `transform`, `load`)?
5.  Are there any key design patterns you intended for us to follow when adding new data sources?
6.  The `provider-a` directory suggests a pattern for specific providers. Is the intention to create a new directory (`provider-noaa`, `provider-openweather`, etc.) for each new integration?

### Data Transformation & Standardization
7.  Are there any implicit business rules or data assumptions in the `transform-data.use-case.ts` that we should be aware of?
8.  Is there a formal document defining the standardized data model that all ETLs must produce before loading into the database? What are the critical fields, units, and data types?

### Configuration & Environment
9.  What are the necessary environment variables or configuration settings required to run this backend locally for development?
10. Are there any specific setup steps or credentials needed to connect to the development TimescaleDB instance?

### Operations & Error Handling
11. How are ETL job failures currently handled and logged? Is there an established pattern for us to follow for new integrations?
12. Are there any common issues or "gotchas" you ran into when building the first ETL that we should watch out for?
