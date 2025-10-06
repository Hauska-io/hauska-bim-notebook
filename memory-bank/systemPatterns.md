# System Patterns

This document describes the system architecture, key technical decisions, and design patterns used in the project.

*   **Data Pipeline & Flow:**
    *   **File Ingestion:** Files are uploaded to AWS S3, which triggers an asynchronous process via SQS and AWS Lambda to pin the file to IPFS. The resulting Content Identifier (CID) is stored in the database, creating a traceable, decentralized reference to the file.
    *   **IoT Data Ingestion:** For the MVP, the system uses a static dataset. The production architecture is designed to trigger a project-specific ETL process to pull historical data from a designated Digital Twin provider upon project creation.
    *   **Per-Sensor Processing Architecture:** Critical architectural decision to process each sensor's data independently rather than concatenating all sensors. This eliminates artificial gap detection issues and ensures accurate data quality metrics. Each sensor is treated as a separate space for thermal comfort analysis.
    *   **Research-Driven Development:** Implementation follows a research-first approach with comprehensive literature review, technical tutorials, Python library exploration, and standards compliance study before coding begins. This ensures proper understanding of thermal comfort standards (ASHRAE 55-2023, ISO 7730) and algorithm implementation strategies.
    *   **Tier 1 Data Cleaning Playbook:** Systematic approach to data cleaning following a structured playbook with specific bullet points: RH physics bounds, time gaps, temperature bounds, air speed bounds, and complete DQL structure. Each bullet point implemented as separate, focused functions with comprehensive Data Quality Log (DQL) tracking.

*   **Data Storage Architecture:**
    *   **Hybrid Storage Model:** The system uses a combination of centralized and decentralized storage to manage different types of data.
    *   **Relational Metadata (PostgreSQL):** Project metadata, sensor configurations, Revit element relationships, and file CIDs are stored in a PostgreSQL database within a dedicated `projects` schema.
    *   **Time-Series Sensor Data (TimescaleDB):** Historical IoT data (e.g., temperature, humidity) is stored in TimescaleDB hypertables within a `telemetry` schema, which is optimized for time-series queries and analysis.
    *   **File Storage (S3 & IPFS):** Raw files are stored in AWS S3, while IPFS is used to create a decentralized, immutable, and versioned storage layer for enriched models and their associated data.

*   **Data Access & APIs:**
    *   **REST API:** A NestJS-based backend provides a RESTful API for all data interactions.
    *   **Data Retrieval:** Data access is handled through specific use cases (e.g., `GetProjectDataUseCase`) that allow for filtering of time-series data by parameters like sensor ID and time range.
    *   **API Documentation:** API endpoints are documented via Swagger UI, providing a clear reference for data scientists to interact with the backend.

*   **Project Organization:**
    *   The project follows a single, unified structure based on a single Cookiecutter Data Science template. This key decision was made to ensure:
        *   **Centralization & Consistency:** All project assets are located in a single repository with a consistent structure, which simplifies navigation, management, and collaboration.
        *   **Code Reusability:** A unified structure promotes the use of shared code for common tasks like data loading and preprocessing, reducing duplication and improving maintainability.
        *   **Simplified Management:** A single project is easier to manage for version control, dependency management, and deployment compared to a fragmented structure of multiple projects.

*   **Development Guidelines & Documentation:**
    *   **Cursor Rules System:** Context-aware development guidelines implemented across project directories:
        *   **Root Level:** Project-wide rules and development environment guidelines
        *   **Notebooks:** Marimo-specific development patterns and best practices
        *   **Data Science Package:** Workflow rules for ML pipelines and data processing
        *   **Documentation:** Standards for maintaining project documentation
    *   **Memory Bank Methodology:** Systematic approach to project knowledge management and continuity
    *   **Enhanced README.md:** Comprehensive getting started guide with data science focus and project organization
    *   **AI Persona:** A "Senior Data Scientist" AI persona has been defined and implemented in `.geminirules` and `.cursorrules` to provide context-aware, strategic, and collaborative development guidance.

*   **Marimo Notebook Development Patterns:**
    *   **Variable Naming Convention:** Unique cell-specific variable naming to prevent Marimo redefinition conflicts. Format: `{cell_purpose}_{variable_type}` (e.g., `validate_sensor_id`, `preprocess_sensor_df`).
    *   **Reactive Programming Compliance:** Each variable defined in exactly one cell, with clear dependencies between cells.
    *   **Per-Sensor Processing:** All data processing functions designed to handle individual sensors independently while maintaining backward compatibility with combined datasets.
    *   **Research Integration:** Notebooks incorporate research findings and standards compliance directly into the implementation, with clear documentation of thermal comfort assumptions, ASHRAE 55-2023 standards, and algorithm choices.
    *   **Data Quality Focus:** Comprehensive data validation, coverage analysis, and quality assessment with detailed logging and traceability for all cleaning operations.
    *   **Cell Consolidation & Display Optimization:** Monolithic cells separated into focused, single-responsibility cells with unique variable naming. Multiple `mo.md()` calls consolidated into single markdown blocks for complete, well-formatted results display. Prevents fragmented output and ensures full visibility of all results.

*   **Data Cleaning & Quality Management:**
    *   **Tier 1 Data Cleaning Playbook:** Structured approach to data cleaning with specific bullet points implemented as separate, focused functions. Each cleaning operation includes comprehensive Data Quality Log (DQL) tracking for full audit trails.
    *   **Data Quality Log (DQL) Structure:** Complete DQL entry structure with timestamp, feature, original_value, cleaned_value, and issue_type. Provides full traceability for all data cleaning operations.
    *   **Function Signature Standardization:** All cleaning functions return tuple: (cleaned_df, dql_entries) for consistent data quality tracking across the pipeline.
    *   **Issue Type Classification:** Standardized issue types (e.g., 'capped_high_rh', 'clipped_low_rh', 'interpolated_time_gap', 'flagged_large_gap') for consistent categorization and reporting of data quality issues.
    *   **Logging Integration:** Production-ready logging with loguru for comprehensive data quality tracking and monitoring.
    *   **Time Gap Cleaning System:** Per-sensor time gap detection and interpolation with linear interpolation for gaps ≤24 hours, large gap flagging for gaps >24 hours, smart handling of numeric vs non-numeric columns, and robust error handling for edge cases.
    *   **Error Handling & Robustness:** Comprehensive validation for timestamps, frequencies, and gap ranges with graceful degradation for problematic data. Type-safe operations and format string handling for DQL display.
    *   **Display Consolidation:** Multiple markdown display calls consolidated into single, well-formatted blocks to prevent fragmented output and ensure complete results visibility.
    *   **Complete DQL Structure:** Simple, focused DQL management system with 3 essential functions (save_dql_entries, load_dql_entries, export_dql_summary) using JSON-based persistence, timestamp serialization, and error handling. Avoids over-engineering while providing complete audit trail capabilities.
    *   **Content Restoration & Documentation:** Comprehensive thermal comfort definitions, assumptions, data dictionary, and standards compliance information integrated directly into notebooks. Provides complete context for thermal comfort calculations with ASHRAE 55-2023 standards and terminology.

*   **Project Timeline Adherence:**
    *   **Original Timeline Structure:** All project documentation and implementation must adhere to the original 5-week timeline structure (Week 1-5) with specific deliverables and exit criteria for each week.
    *   **Exit Criteria Compliance:** Each week's exit criteria must be fully met before proceeding to the next week. No custom phases or timeline modifications without stakeholder approval.
    *   **Documentation Consistency:** Memory bank files, DoR/DoD documents, and implementation status must all reflect the same timeline structure and progress assessment.
    *   **Progress Tracking:** Progress percentages and status indicators must accurately reflect position within the original timeline structure, not custom phases or alternative progress metrics.

*   **Strategic Export & Validation Patterns:**
    *   **Prototype-First Approach:** Focus on creating prototype zone reports in Marimo for stakeholder validation before full Revit integration
    *   **Stakeholder Validation Strategy:** Demonstrate usefulness and value proposition through Marimo-based prototype before expensive production implementation
    *   **Iterative Development:** Get early feedback and iterate on concept before full implementation
    *   **Risk Mitigation:** Validate thermal comfort analysis approach before full production implementation
    *   **Export Strategy Evolution:** Export focus shifted from "Revit integration" to "Prototype Zone Reports" for better stakeholder engagement and validation

*   **Thermal Comfort Calculation Patterns:**
    *   **Dynamic Feature Engineering:** Space-specific metabolic rates based on actual sensor names (bedrooms: 1.0 met, kitchen: 1.4 met, office: 1.0 met, garage: 1.2 met, yard: 1.6 met) for realistic thermal comfort analysis
    *   **Default Parameter Strategy:** Standard office clothing insulation (0.5 clo) and mean radiant temperature assumption (equal to air temperature) for consistent baseline calculations
    *   **DataFrame-Driven Calculations:** PMV/PPD calculations use engineered DataFrame features directly instead of static configuration objects for more accurate, dynamic results
    *   **Comprehensive Schema Validation:** Automatic timestamp conversion, data type validation, and field presence verification ensure data quality before thermal comfort calculations
    *   **Space-Specific Analysis:** Each sensor treated as independent space with appropriate thermal comfort parameters for accurate comfort assessment
    *   **Error Handling & Robustness:** Comprehensive validation for data types, field presence, and edge cases with graceful degradation and user feedback
    *   **Performance Optimization:** Streamlined code with consolidated display statements and efficient data processing for better notebook performance
    *   **Space-Level Rollup Analysis:** Comprehensive rollup metrics including mean PMV, median PMV, PMV IQR, mean PPD, worst hour PMV, comfort percentage, and sample count for business intelligence
    *   **Performance Ranking System:** Space performance ranking sorted by mean PMV (closer to 0 is better) for actionable insights and prioritization
    *   **Business Intelligence Integration:** Enhanced capabilities for HVAC tuning, energy optimization, and maintenance prioritization through space-level comfort assessment

*   **Data Mapping & Column Standardization Patterns:**
    *   **Humidity Data Mapping Fix:** Critical fix to ensure `'Humid': 'rh_pct'` correctly maps actual humidity data from CSV files instead of defaulting to 50%. This ensures accurate thermal comfort calculations using real sensor data.
    *   **Column Standardization Function:** Handles inconsistent CSV column names across all sensor files by mapping sensor-specific `{sensor}_avg_value` columns to standardized `avg_value` for consistent data processing.
    *   **Complete Sensor Coverage:** Verified comprehensive coverage of all sensor-specific `_avg_value` patterns: GARG, KZNA, OFFC, YARD, YPN, YPN2, YPN3, bath, STUDY. Dynamic fallback mapping handles any future sensor-specific columns ending with `_avg_value`.
    *   **Robust Data Loading:** Enhanced `standardize_column_names` function with dynamic handling and comprehensive logging for transparency in column mapping process. Ensures data loading works correctly for all 17 CSV files in data/external directory.
    *   **Data Type Preservation:** Maintains original CSV files while ensuring consistent data processing through standardized column mapping and data type validation.
    *   **Physics Bounds Integration:** RH physics bounds cleaning automatically applies to the correctly mapped `rh_pct` column, ensuring values are capped at 0-100% range with complete DQL tracking.
    *   **Validation Chain:** Data mapping → column standardization → physics bounds cleaning → DQL tracking creates a complete validation chain for data quality assurance.

*   **Export & Data Persistence Patterns:**
    *   **Per-Sensor Export Architecture:** Individual CSV files created for each sensor zone (bath_EMY_thermal_comfort.csv, GARG_EMY_thermal_comfort.csv, etc.) to maintain per-sensor processing philosophy and enable independent analysis.
    *   **Comprehensive Export Schema:** Complete export schema including project_id, space_id, space_name, timestamps, thermal comfort metrics (PMV, PPD, comfort_band), and data quality flags for full traceability.
    *   **Marimo Variable Conflict Resolution:** Unique variable naming in export loops (export_sensor_id) to prevent Marimo redefinition conflicts while maintaining clear, descriptive variable names.
    *   **Export Summary & Validation:** Comprehensive export summary with file count, total records, schema columns, and sample data display for immediate validation of export results.
    *   **Data Quality Integration:** Export includes data_quality_flag, data_path_version, and run_id for complete audit trail and version control of thermal comfort analysis results.

*   **Data Science to Backend Handoff Patterns:**
    *   **Clear Documentation & Specifications:** Document algorithm specifications, input/output schemas, performance requirements, and error handling patterns. Provide complete mathematical formulas and technical specifications for backend implementation. Include ASHRAE standards compliance, thermal comfort assumptions, and algorithm research findings.
    *   **Reference Implementation:** Create clean, well-documented Python code with comprehensive test cases, edge case handling, and performance considerations. Include unit tests, integration tests, and validation examples. Provide authoritative reference implementation that backend developers can translate to TypeScript/SQL.
    *   **Backend-Compatible Schema:** Ensure data types, column names, and result formats match backend entity expectations. Use consistent naming conventions and data structures that align with existing backend patterns. Export results in backend-compatible formats (CSV, JSON) with proper data types and structure for seamless integration.
    *   **Export & Integration Ready:** Provide CSV export formats, API-ready schemas, and integration examples. Include specific backend integration code samples and performance benchmarks. Export includes project_id, space_id, timestamps, thermal comfort metrics, and data quality flags for complete audit trail.
    *   **Validation & Testing:** Implement comprehensive data validation, error handling, and edge case management. Provide test cases for individual functions and end-to-end workflows. Include physics bounds validation, time gap handling, and data quality assessment with complete DQL tracking.
    *   **Professional Code Quality:** Use type hints, proper logging, graceful error handling, and clear documentation. Follow existing project conventions and coding standards. Include comprehensive docstrings, inline comments, and error handling patterns that backend developers can replicate.
    *   **Performance Considerations:** Document expected performance metrics, response times, and scalability requirements for backend implementation. Include data sampling strategies for large datasets and optimization techniques for production environments.
    *   **Space-Level Analysis:** Provide space-level rollup analysis with performance ranking and comfort assessment. Include business intelligence capabilities for HVAC tuning, energy optimization, and maintenance prioritization through comprehensive thermal comfort metrics.

*   **Backend Service Integration Patterns:**
    *   **Authoritative Backend Pattern:** Reference `simulation.service.ts` as the authoritative backend implementation pattern for all simulation types. Follow existing backend service architecture, entity patterns, and database integration approaches. Note: Backend patterns are subject to change if not used in production.
    *   **Entity Mapping:** Map data science outputs to `SimulationResultEntity` and related database entities. Ensure consistent data types, column names, and result formats that align with existing backend entity patterns and database schemas.
    *   **API Contract Alignment:** Ensure handoff outputs match backend API expectations and database schemas. Export results in backend-compatible formats (CSV, JSON) with proper data types and structure for seamless backend integration.
    *   **Database Integration:** Reference TimescaleDB for time-series data and PostgreSQL for metadata. Follow existing database schema patterns and entity relationships for consistent data storage and retrieval.

*   **Simulation Standards Compliance Framework:**
    *   **Condensation Risk Simulation:** Follow ISO 13788 standards for surface condensation analysis. Include surface temperature analysis, material property mapping, and thermal performance calculations according to building physics standards.
    *   **Thermal Comfort Simulation:** Follow ASHRAE 55-2023 standards for thermal comfort analysis. Include PMV/PPD calculations, comfort band classification, and space-level comfort assessment according to thermal comfort standards.
    *   **Energy Anomaly Detection Simulation:** Follow ASHRAE 90.1 standards for energy analysis and Building Data Genome methodologies for anomaly detection. Include energy consumption baselines, EUI (Energy Use Intensity) calculations, and statistical anomaly detection according to energy efficiency standards.
    *   **Soil Analysis Simulation:** Follow geotechnical engineering standards for foundation stability analysis. Include soil property mapping, foundation stability calculations, and geotechnical parameter analysis according to soil mechanics standards.
    *   **Future Simulation Types:** Wind analysis (ASCE 7), structural analysis (ACI/AISC), and other simulation types with appropriate standards compliance. Each simulation type must follow relevant industry standards and building codes.

*   **Simulation Type Development Framework:**
    *   **Simulation-Specific Patterns:** Create simulation-specific handoff patterns as each simulation type is developed. Patterns will be added to this documentation as new simulation types are implemented.
    *   **Standards Integration:** Each simulation type must include appropriate standards compliance, algorithm documentation, and backend integration patterns.
    *   **Backend Service Alignment:** All simulation types must align with existing backend service patterns and database schemas for consistent integration.
    *   **Future Expansion:** Framework ready for new simulation types with flexible patterns that can be adapted to specific simulation requirements.

*   **Energy Anomaly Detection Patterns:**
    *   **Data Preprocessing Architecture:** Energy consumption data resampling (hourly/daily), missing value handling, outlier bounds checking (drop sensors with >25% anomalies flagged as invalid), and unit standardization (all kWh/kW standardized).
    *   **Anomaly Detection Engine:** Baseline + residual method implementation with expected values from rolling mean or regression on outdoor air temperature (OAT), z-score computation and flagging system (`safe / near / risk` classification).
    *   **Schema Design:** Standardized schema `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class}` for consistent data structure across all energy anomaly detection implementations.
    *   **Rollup Analysis:** Per-space/meter summary calculations including percentage anomalous hours, anomaly counts, and average residual values for business intelligence and prioritization.
    *   **Export & Integration:** JSON + CSV exports aligned with schema, Marimo dashboard with tables and anomaly trend plots, export buttons for CSV/JSON, and complete traceability with run history logging.
    *   **Research-Driven Approach:** Comprehensive research on anomaly detection baselines (ASHRAE EUI, Building Data Genome, rolling window methods) before implementation, ensuring industry-standard approaches.
    *   **Data Preconditions Gate:** Energy consumption streams ≥30 days per meter/space, missing data rate ≤10% after resampling, units confirmed (all kWh/kW), timestamps standardized to ISO-8601, sensor IDs mapped to project element IDs.
    *   **Assumption Pack Versioning:** Lock baseline method, z-score threshold, rolling window length, missingness strategy with `assumption_pack_version` for complete traceability.
    *   **Promote-to-Revit Checklist:** Schema v1 frozen and documented, sample JSON and CSV payloads generated, results validated for at least 3 spaces/meters, classification mapping defined (`safe`, `near`, `risk`), run history logging enabled (`run_id`, versions), backlog tickets created (Revit importer, parameter bindings, color rules, UI panel).

*   **Multi-Feature Development Coordination:**
    *   **Shared Infrastructure Patterns:** Leverage existing data preprocessing, Marimo notebook development, and export patterns from Thermal Comfort implementation for Energy Anomaly Detection.
    *   **Timeline Coordination:** Thermal Comfort (completed, awaiting validation) and Energy Anomaly Detection (starting Week 1) can proceed independently with shared infrastructure components.
    *   **Backend Integration Sequencing:** Thermal Comfort backend integration (Week 3-5) can proceed in parallel with Energy Anomaly Detection development (Week 1-5) using established handoff patterns.
    *   **Stakeholder Communication:** Clear separation of feature status (Thermal Comfort: completed/validating, Energy Anomaly Detection: starting) with coordinated demo schedules and deliverables.

*   **Stakeholder Feedback Implementation Patterns:**
    *   **Date Range Extension:** Extend simulation date ranges beyond initial constraints (2030 → 2050 cap) while maintaining indefinite capability. Fix Marimo date picker default value logic to prevent current date fallback. Resolve datetime type conflicts in date comparisons for seamless user experience.
    *   **Strategic Disclaimer Placement:** Implement legal disclaimers strategically on Cover Page and Appendix only, using smaller font styling for professional appearance. Remove redundant disclaimers from middle sections to reduce visual clutter while maintaining legal coverage.
    *   **User Guidance Enhancement:** Add comprehensive 0% PPD issue documentation with enhanced legend explanations, interactive help toggles, and detailed troubleshooting guidance. Update UI labels for clarity and add inline help text for immediate user support.
    *   **Future Improvements Documentation:** Create dedicated future improvements files with comprehensive roadmaps, implementation phases, and success metrics. Move future enhancements out of feedback documents for better organization and stakeholder communication.
    *   **Professional Presentation:** Maintain clean, professional presentation while adding comprehensive user guidance. Balance functionality with user experience to ensure stakeholder confidence and adoption.

*   **DoR/DoD Summary Table Pattern:**
    *   **Inputs:** Energy data streams (kWh/kW) + context (Temp, occupancy proxy, calendar) - used consistently in pipeline
    *   **Data Quality Gates:** ≥30 days, ≤10% gaps, validated units - preprocessing applied, gaps handled
    *   **Assumptions:** Thresholds, rolling window length, missingness strategy documented - assumptions logged (`assumption_pack_version`)
    *   **Schema:** Draft schema `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class}` - frozen schema v1, JSON + CSV export
    *   **Processing:** Resampling & preprocessing implemented - anomaly detection pipeline stable (rolling baseline + z-score)
    *   **Outputs:** Draft per-point anomaly log - per-point + per-space summary available
    *   **Traceability:** Run ID, data path versioning set - run history fully logged
    *   **Integration:** Schema skeleton aligned with backend expectations - sample payloads validated; Promote-to-Revit gates GREEN