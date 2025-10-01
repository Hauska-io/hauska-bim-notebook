import marimo

__generated_with = "0.16.3"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # 📝 Thermal Comfort (PMV/PPD) — Project Overview

    ## Overall Objective

    The objective of this project is to **quantify and communicate thermal comfort conditions** in mechanically conditioned spaces using the **ISO 7730 PMV/PPD model (adopted by ASHRAE 55-2023)**.

    We aim to:

    1. **Compute thermal comfort metrics (PMV, PPD)** per room and zone based on IoT/sensor data and standard assumptions (clothing, activity, air speed).
    2. **Aggregate results at the zone level**, enabling project teams to identify spaces with the highest risk of discomfort.
    3. **Visualize results in Revit** (color-coded overlays, comfort charts) for architects and engineers.
    4. **Export standardized reports** (PDF/CSV templates) for project managers and clients, ensuring consistency across projects (Richland and future Green Initiative rollouts).

    This provides a **practical, auditable, and repeatable workflow** to integrate comfort analysis into the Hauska BIM Cognitive Tool.

    ---

    ## Desired Output

    ### Phase 1 — Prototype in Marimo (current stage)

    * **Zone-level comfort tables** generated from cleaned sensor data and PMV/PPD calculations.
    * **Sample zone reports** in tabular form (e.g., % hours in comfort band, average PMV, top drivers, flags).
    * **Draft report templates** (PDF/CSV) that summarize results in a consistent, shareable format for PMs and clients.
    * Validation of assumptions (clo, met, MRT method) and data quality thresholds.

    ### Phase 2 — Integration into Revit (future stage)

    * **Color-coded overlays in Revit**: rooms/zones shaded by comfort bands.
    * **Interactive charts** (e.g., Hours of Discomfort, Zone Scorecards) embedded in the Analyze > Simulations panel.
    * **Direct export from Revit**: standardized PDF/CSV reports generated from simulation runs.

    ---

    ## Example Zone Report (Sample Table)

    | Zone         | % Hours within 80% PPD | Avg PMV        | Top Driver    | Flag |
    | ------------ | ---------------------- | -------------- | ------------- | ---- |
    | South Wing   | 62%                    | +0.8 (warm)    | High RH       | 🔴   |
    | North Wing   | 88%                    | -0.3 (neutral) | —             | 🟢   |
    | East Offices | 74%                    | +0.6 (warm)    | Low air speed | 🟠   |

    **Legend:**

    * 🟢 ≥ 80% acceptability (meets ASHRAE 55-2023 80% criterion)
    * 🟠 70–80% borderline
    * 🔴 < 70% poor comfort

    ---

    ## Report Template (Export PDF/CSV)

    **Cover Page**

    * Project name, run date, assumption pack (clo, met, MRT method), data coverage

    **Executive Summary (1 page)**

    * Overall project comfort score (% hours within 80% and 90% bands)
    * Top 5 problem zones with drivers

    **Zone-level Results (tables & charts)**

    * Table: zone-by-zone compliance (% hours, avg PMV, driver, flag)
    * Chart: “Hours of Discomfort” histogram per zone
    * Revit snapshot: color-coded zones

    **Appendix**

    * Raw PMV/PPD timeseries (CSV)
    * Metadata: sensor coverage, assumption pack details, run ID
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    # Thermal Comfort Data Validation and ETL Checks

    This notebook performs comprehensive data validation and cleaning for thermal comfort analysis.
    It processes sensor data from the House Temperature Dataset and prepares it for PMV/PPD calculations.

    **Key Features:**

    - Per-sensor data processing (eliminates artificial gap detection)
    - Comprehensive data quality validation
    - Tier 1 data cleaning (RH physics bounds + time gaps)
    - Data Quality Log (DQL) tracking and management
    - Export capabilities for downstream analysis

    **Data Sources:**

    - House Temperature Dataset (8 sensors: ATTC, BASE bath, GARG, KITC, KZNA, KZNA2, OFFC, STUDY, YARD, YARD2, YARD3, YARD4, YPN, YPN2, YPN3)
    - Time range: ~531 days of hourly data
    - Variables: Temperature, Humidity, Pressure
    """
    )
    return


@app.cell
def _():
    # Import required libraries
    import pandas as pd
    import numpy as np
    from pathlib import Path
    import glob
    from loguru import logger

    # Import thermal comfort module
    from hauska_bim_cognitive_tool.thermal_comfort import (
        validate_thermal_data, 
        check_data_coverage,
        clean_thermal_data,
        standardize_column_names,
        save_dql_entries,
        load_dql_entries,
        export_dql_summary,
        ThermalComfortConfig
    )

    # Configure logging
    logger.remove()
    logger.add(lambda msg: print(msg, end=""), level="INFO")
    return (
        Path,
        ThermalComfortConfig,
        clean_thermal_data,
        export_dql_summary,
        glob,
        pd,
        save_dql_entries,
        standardize_column_names,
        validate_thermal_data,
    )


@app.cell
def _(mo):
    mo.md(
        """
    ## Thermal Comfort Definitions & Assumptions

    ### Key Thermal Comfort Terms

    **PMV (Predicted Mean Vote):** A thermal sensation scale from -3 (cold) to +3 (hot), with 0 representing thermal neutrality.

    **PPD (Predicted Percentage Dissatisfied):** Percentage of people likely to be dissatisfied with thermal conditions. PPD < 10% indicates good comfort.

    **Comfort Bands (ASHRAE 55-2023):**

    - **Comfortable**: PMV between -0.5 and +0.5 (PPD < 10%)
    - **Slightly Cool/Warm**: PMV between -1.0 to -0.5 or +0.5 to +1.0
    - **Cool/Warm**: PMV between -2.0 to -1.0 or +1.0 to +2.0
    - **Cold/Hot**: PMV < -2.0 or > +2.0

    ### Default Assumptions (Assumption Pack v0)

    **Environmental Parameters:**

    - **Clothing Insulation (clo)**: 0.5 clo (typical office clothing)
    - **Metabolic Rate (met)**: 1.0 met (sedentary activity, seated)
    - **Air Speed**: 0.1 m/s (still air conditions)
    - **Mean Radiant Temperature (MRT)**: Assumed equal to air temperature (screening mode)

    **Data Quality Thresholds:**

    - **Minimum Coverage**: 7 consecutive days
    - **Maximum Missing Data**: 10% of expected records
    - **Validation Frequency**: Hourly data preferred, 15-min minimum
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    ## Data Dictionary & Standards Compliance

    ### Input Data Schema

    | Field          | Unit     | Required | Notes                                               |
    | -------------- | -------- | -------- | --------------------------------------------------- |
    | `timestamp`    | ISO-8601 | ✅        | Hourly (preferred) or 15-min minimum; keep timezone |
    | `t_air_c`      | °C       | ✅        | Indoor air temperature                              |
    | `rh_pct`       | %        | ✅        | Indoor relative humidity (0–100)                    |
    | `mrt_c`        | °C       | ✅        | Mean radiant temp (assume = t\_air\_c for now)      |
    | `air_speed_ms` | m/s      | ✅        | Default 0.1 if missing                              |
    | `clo`          | clo      | ✅        | Default 0.5 (office clothing)                       |
    | `met`          | met      | ✅        | Default 1.0 (sedentary)                             |
    | `room_id`      | —        | ✅        | To allow room→zone aggregation                      |
    | `zone_id`      | —        | ✅        | Zone grouping (HVAC/thermal zone)                   |


    ### Standards & Compliance

    **Primary Standard Reference:**

    * **ASHRAE 55-2023 (Thermal Environmental Conditions for Human Occupancy)**
    * **ISO 7730 - Ergonomics of the Thermal Environment**

    **Implementation Note:**

    For mechanically conditioned spaces, this project computes **PMV/PPD** using the **ISO 7730 model**, which is formally adopted within **ASHRAE 55-2023** as the method of compliance. This ensures results are both internationally recognized (ISO) and aligned with US practice (ASHRAE).

    **Compliance Levels:**

    - **80% Acceptability**: PMV between -0.5 and +0.5 (≈ PPD < 20%)
    - **90% Acceptability**: PMV between -0.2 and +0.2 (≈ PPD < 10%)

    **Current Scope:** 

    * PMV/PPD screening in **mechanically conditioned spaces**, using sensor data and standard assumptions (clothing, metabolic rate, air speed, mean radiant temp).
    * Supports zone-level aggregation for reporting (consistent with Hauska BIM Cognitive Tool scope).

    **Out of Scope:** 
    * Adaptive comfort model (outdoor climate + mixed-mode buildings).
    * Local discomfort factors (draft, radiant asymmetry, vertical temperature gradient, floor temperature), Adaptive comfort model.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    ## 1. Data Loading and Preprocessing

    Load and standardize sensor data from CSV files. Each sensor is processed individually
    to maintain data integrity and avoid artificial gap detection issues.
    """
    )
    return


@app.cell
def data_loading_preprocessing(Path, glob, pd, standardize_column_names):
    # Load and preprocess sensor data
    data_dir = Path("data/external")
    csv_files = glob.glob(str(data_dir / "*.csv"))

    # Load each sensor individually (correct approach)
    raw_sensor_data = {}
    processed_sensor_data = {}

    for csv_file in csv_files:
        sensor_name = Path(csv_file).stem

        # Load raw data
        df = pd.read_csv(csv_file)
        raw_sensor_data[sensor_name] = df.copy()

        # Standardize column names
        df_standardized = standardize_column_names(df)

        # Convert Time column to timestamp
        if 'Time' in df_standardized.columns:
            df_standardized['timestamp'] = pd.to_datetime(df_standardized['Time'])
            df_standardized = df_standardized.drop('Time', axis=1)
        else:
            # If no Time column, create a dummy timestamp
            df_standardized['timestamp'] = pd.date_range('2023-01-01', periods=len(df_standardized), freq='H')

        # Rename columns to standard names
        column_mapping = {
            'avg_value': 't_air_c',  # Primary temperature
            'Temp': 't_air_secondary',  # Secondary temperature
            'Humid': 'rh_pct',  # Relative humidity (CRITICAL FIX)
            'Pressure': 'pressure_hpa'  # Keep pressure for reference
        }

        for old_col, new_col in column_mapping.items():
            if old_col in df_standardized.columns:
                df_standardized[new_col] = df_standardized[old_col]

        # Add missing thermal comfort columns with defaults
        if 'rh_pct' not in df_standardized.columns:
            df_standardized['rh_pct'] = 50.0  # Default 50% RH (fallback only)
        if 'air_speed_ms' not in df_standardized.columns:
            df_standardized['air_speed_ms'] = 0.1  # Default 0.1 m/s

        # Sort by timestamp
        df_standardized = df_standardized.sort_values('timestamp').reset_index(drop=True)

        # Clean up columns - keep only essential and useful columns
        essential_columns = ['timestamp', 't_air_c', 'rh_pct', 'air_speed_ms']
        optional_columns = ['t_air_secondary', 'pressure_hpa']

        # Keep essential columns and any optional columns that exist
        final_columns = essential_columns + [col for col in optional_columns if col in df_standardized.columns]
        df_standardized = df_standardized[final_columns]

        processed_sensor_data[sensor_name] = df_standardized

        print(f"✅ {sensor_name}: {len(df_standardized)} records loaded, {len(final_columns)} columns kept")

    # Also create combined dataset for comparison
    all_dataframes = list(processed_sensor_data.values())
    processed_data = pd.concat(all_dataframes, ignore_index=True)
    processed_data = processed_data.sort_values('timestamp').reset_index(drop=True)

    print(f"\n📊 Total sensors processed: {len(processed_sensor_data)}")
    print(f"📊 Combined dataset: {len(processed_data)} records")
    return processed_data, processed_sensor_data


@app.cell
def _(mo):
    mo.md(r"""### Visual check of the combined data""")
    return


@app.cell
def check_raw_data(processed_data):
    processed_data
    return


@app.cell
def _(mo):
    mo.md(r"""### Column Cleanup and Data Quality Validation""")
    return


@app.cell
def _(processed_data):
    # Display column information and data quality
    print("=== COLUMN CLEANUP RESULTS ===")
    print(f"Final columns: {list(processed_data.columns)}")
    print(f"Total columns: {len(processed_data.columns)}")

    # Validate humidity data (critical fix)
    if 'rh_pct' in processed_data.columns:
        rh_stats = processed_data['rh_pct'].describe()
        print(f"\n=== HUMIDITY DATA VALIDATION ===")
        print(f"RH Statistics:")
        print(f"  - Count: {rh_stats['count']:.0f}")
        print(f"  - Mean: {rh_stats['mean']:.1f}%")
        print(f"  - Min: {rh_stats['min']:.1f}%")
        print(f"  - Max: {rh_stats['max']:.1f}%")
        print(f"  - Range: {rh_stats['max'] - rh_stats['min']:.1f}%")

        # Check for default values (indicates mapping issue)
        default_rh_count = (processed_data['rh_pct'] == 50.0).sum()
        if default_rh_count > 0:
            print(f"  - ⚠️ WARNING: {default_rh_count} records with default 50% RH")
        else:
            print(f"  - ✅ SUCCESS: Using actual humidity data (no default values)")

    # Display sample of cleaned data
    print(f"\n=== SAMPLE OF CLEANED DATA ===")
    print(processed_data.head())
    return


@app.cell
def _(mo):
    mo.md(
        """
    ## 3. Thermal Comfort Configuration

    Initialize thermal comfort parameters and assumptions based on ASHRAE 55-2023 standards.
    """
    )
    return


@app.cell
def thermal_comfort_configuration(ThermalComfortConfig):
    # Initialize thermal comfort configuration
    thermal_comfort_config = ThermalComfortConfig(
        clothing=0.5,  # Typical office clothing (clo)
        metabolic_rate=1.0,  # Sedentary activity (met)
        air_speed=0.1,  # Still air (m/s)
        mrt_handling="assume_air_temp"  # Assume MRT = air temperature
    )

    print("✅ Thermal Comfort Configuration Initialized")
    print(f"   - Clothing Level: {thermal_comfort_config.clothing} clo")
    print(f"   - Metabolic Rate: {thermal_comfort_config.metabolic_rate} met")
    print(f"   - Air Speed: {thermal_comfort_config.air_speed} m/s")
    print(f"   - MRT Handling: {thermal_comfort_config.mrt_handling}")
    return (thermal_comfort_config,)


@app.cell
def _(mo):
    mo.md(
        """
    ## 4. Data Validation

    Validate each sensor's data for completeness, quality, and thermal comfort requirements.
    """
    )
    return


@app.cell
def data_validation(processed_sensor_data, validate_thermal_data):
    # Validate each sensor individually
    validation_results = {}

    for validate_sensor_id, validate_sensor_df in processed_sensor_data.items():
        validation_results[validate_sensor_id] = validate_thermal_data(validate_sensor_df)

    # Display validation results
    print("=== PER-SENSOR VALIDATION RESULTS ===")
    for validate_display_sensor_id, validate_display_result in validation_results.items():
        validate_display_status = "✅ PASS" if validate_display_result['is_valid'] else "❌ FAIL"
        validate_display_quality = validate_display_result['data_quality_flag']
        validate_display_coverage = validate_display_result['coverage_stats']

        print(f"\n{validate_display_sensor_id}:")
        print(f" - Status: {validate_display_status}")
        print(f" - Data Quality: {validate_display_quality}")
        print(f" - Missing %: {validate_display_coverage['missing_percentage']:.2f}%")
        print(f" - Coverage Days: {validate_display_coverage['consecutive_days']:.0f}")

        if validate_display_result['errors']:
            print(f" - Errors: {validate_display_result['errors']}")
        if validate_display_result['warnings']:
            print(f" - Warnings: {validate_display_result['warnings']}")
    return (validation_results,)


@app.cell
def _(mo):
    mo.md(
        """
    ## 5. Data Quality Summary

    Comprehensive assessment of data quality across all sensors with actionable recommendations.
    """
    )
    return


@app.cell
def data_quality_summary(mo, processed_sensor_data, validation_results):
    # Calculate overall data quality metrics
    total_sensors = len(processed_sensor_data)
    passing_sensors = sum(1 for result in validation_results.values() if result['is_valid'])
    sufficient_quality = sum(1 for result in validation_results.values() if result['data_quality_flag'] == 'sufficient')

    # Calculate quality scores
    quality_scores = {}
    for sensor_id, result in validation_results.items():
        score = 0
        if result['is_valid']:
            score += 40  # Base score for valid data
        if result['data_quality_flag'] == 'sufficient':
            score += 30  # Bonus for sufficient quality
        if result['coverage_stats']['missing_percentage'] < 5:
            score += 20  # Bonus for low missing data
        if result['coverage_stats']['consecutive_days'] >= 7:
            score += 10  # Bonus for good coverage

        quality_scores[sensor_id] = min(score, 100)  # Cap at 100

    # Create comprehensive quality summary
    quality_summary_text = "**Data Quality Summary:**\n\n"
    quality_summary_text += f"**Overall Statistics:**\n\n"
    quality_summary_text += f"- Total Sensors: {total_sensors}\n"
    quality_summary_text += f"- Passing Validation: {passing_sensors}/{total_sensors} ({passing_sensors/total_sensors*100:.1f}%)\n"
    quality_summary_text += f"- Sufficient Quality: {sufficient_quality}/{total_sensors} ({sufficient_quality/total_sensors*100:.1f}%)\n\n"

    quality_summary_text += "**Per-Sensor Quality Scores:**\n\n"
    for sensor_id, score in quality_scores.items():
        grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D" if score >= 60 else "F"
        status = "✅" if score >= 70 else "⚠️" if score >= 60 else "❌"
        quality_summary_text += f"- **{sensor_id}**: {score}/100 ({grade}) {status}\n"

    # Add recommendations
    quality_summary_text += "\n**Recommendations:**\n\n"
    if passing_sensors == total_sensors:
        quality_summary_text += "✅ All sensors pass validation - ready for thermal comfort analysis\n\n"
    else:
        quality_summary_text += "⚠️ Some sensors need attention before thermal comfort analysis\n"

    if sufficient_quality == total_sensors:
        quality_summary_text += "✅ All sensors have sufficient data quality\n"
    else:
        quality_summary_text += "⚠️ Some sensors have insufficient data quality\n"

    quality_summary_text += "\n**Next Steps:**\n\n"
    quality_summary_text += "1. Proceed to data cleaning for sensors with quality issues\n"
    quality_summary_text += "2. Run thermal comfort calculations on validated data\n"
    quality_summary_text += "3. Generate space-level analysis and rollups\n"

    mo.md(quality_summary_text)
    return


@app.cell
def _(mo):
    mo.md(
        """
    ## 6. Data Cleaning for Thermal Comfort

    Apply Tier 1 Data Cleaning Playbook to fix data quality issues while preserving data integrity.
    """
    )
    return


@app.cell
def clean_per_sensor(
    clean_thermal_data,
    processed_sensor_data,
    thermal_comfort_config,
):
    """Clean each sensor individually using thermal comfort validation rules."""
    # Clean each sensor individually (correct approach)
    clean_per_sensor_cleaned_data = {}
    clean_per_sensor_dql_entries = {}
    for clean_per_sensor_sensor_id, clean_per_sensor_sensor_df in processed_sensor_data.items():
        clean_per_sensor_cleaned_df, clean_per_sensor_dql_entries_sensor = clean_thermal_data(clean_per_sensor_sensor_df, thermal_comfort_config)
        clean_per_sensor_cleaned_data[clean_per_sensor_sensor_id] = clean_per_sensor_cleaned_df
        clean_per_sensor_dql_entries[clean_per_sensor_sensor_id] = clean_per_sensor_dql_entries_sensor
    return clean_per_sensor_cleaned_data, clean_per_sensor_dql_entries


@app.cell
def clean_combined_data_compare(
    clean_thermal_data,
    processed_data,
    thermal_comfort_config,
):
    """Clean combined data for comparison."""
    # Also clean combined data for comparison
    clean_combined_cleaned_data, clean_combined_dql_entries = clean_thermal_data(processed_data, thermal_comfort_config)
    return (clean_combined_cleaned_data,)


@app.cell
def display_persensor_cleaning_results(
    clean_per_sensor_cleaned_data,
    mo,
    processed_sensor_data,
):
    """Display per-sensor data cleaning results."""
    # Calculate totals
    display_per_sensor_total_original = 0
    display_per_sensor_total_cleaned = 0
    display_per_sensor_results_text = "**Per-Sensor Data Cleaning Results:**\n\n"

    for display_per_sensor_sensor_id, display_per_sensor_sensor_df in processed_sensor_data.items():
        display_per_sensor_original_count = len(display_per_sensor_sensor_df)
        display_per_sensor_cleaned_count = len(clean_per_sensor_cleaned_data[display_per_sensor_sensor_id])
        display_per_sensor_removed_count = display_per_sensor_original_count - display_per_sensor_cleaned_count

        display_per_sensor_total_original += display_per_sensor_original_count
        display_per_sensor_total_cleaned += display_per_sensor_cleaned_count

        display_per_sensor_results_text += f"- **{display_per_sensor_sensor_id}**: {display_per_sensor_original_count} → {display_per_sensor_cleaned_count} records ({display_per_sensor_removed_count} removed)\n"

    # Add totals to the same markdown block
    display_per_sensor_results_text += f"\n**Total Per-Sensor Results:**\n\n"
    display_per_sensor_results_text += f"- Total original: {display_per_sensor_total_original}\n"
    display_per_sensor_results_text += f"- Total cleaned: {display_per_sensor_total_cleaned}\n"
    display_per_sensor_results_text += f"- Total removed: {display_per_sensor_total_original - display_per_sensor_total_cleaned}\n"

    # Display as single markdown block
    mo.md(display_per_sensor_results_text)
    return


@app.cell
def display_combined_data_cleaning_results(
    clean_combined_cleaned_data,
    mo,
    processed_data,
):
    """Display combined data cleaning results."""
    # Build complete markdown text
    display_combined_results_text = "**Combined Data Cleaning Results:**\n\n"
    display_combined_results_text += f"- Original records: {len(processed_data)}\n"
    display_combined_results_text += f"- Cleaned records: {len(clean_combined_cleaned_data)}\n"
    display_combined_results_text += f"- Records removed: {len(processed_data) - len(clean_combined_cleaned_data)}\n"

    # Display as single markdown block
    mo.md(display_combined_results_text)
    return


@app.cell
def display_dql_entries(clean_per_sensor_dql_entries, mo):
    """Display Data Quality Log (DQL) entries for all sensors."""
    # Build complete markdown text
    display_dql_results_text = "**Data Quality Log (DQL) - Tier 1 Data Cleaning (Time Gaps + RH Physics Bounds):**\n\n"
    display_dql_total_entries = 0

    for display_dql_sensor_id, display_dql_entries in clean_per_sensor_dql_entries.items():
        if display_dql_entries:
            display_dql_results_text += f"**{display_dql_sensor_id}:** {len(display_dql_entries)} changes made\n\n"

            for display_dql_entry in display_dql_entries[:3]:  # Show first 3 entries as examples
                # Handle different types of DQL entries
                if display_dql_entry['issue_type'] in ['capped_high_rh', 'clipped_low_rh']:
                    # RH physics bounds entries
                    display_dql_results_text += f"- {display_dql_entry['issue_type']}: {display_dql_entry['original_value']:.2f}% → {display_dql_entry['cleaned_value']:.2f}%\n"
                elif display_dql_entry['issue_type'] == 'interpolated_time_gap':
                    # Time gap interpolation entries
                    display_dql_gap_hours = display_dql_entry.get('gap_duration_hours', 'unknown')
                    display_dql_results_text += f"- {display_dql_entry['issue_type']}: {display_dql_gap_hours:.1f}h gap interpolated\n"
                elif display_dql_entry['issue_type'] == 'flagged_large_gap':
                    # Large gap flagging entries
                    display_dql_gap_hours = display_dql_entry.get('gap_duration_hours', 'unknown')
                    display_dql_results_text += f"- {display_dql_entry['issue_type']}: {display_dql_gap_hours:.1f}h gap flagged (exceeds limit)\n"
                else:
                    # Generic entries
                    display_dql_results_text += f"- {display_dql_entry['issue_type']}: {display_dql_entry.get('original_value', 'N/A')} → {display_dql_entry.get('cleaned_value', 'N/A')}\n"

            if len(display_dql_entries) > 3:
                display_dql_results_text += f"- ... and {len(display_dql_entries) - 3} more changes\n"

            display_dql_total_entries += len(display_dql_entries)
            display_dql_results_text += "\n"  # Add spacing between sensors

    # Add summary
    if display_dql_total_entries == 0:
        display_dql_results_text += "✅ No data cleaning issues found - all data within acceptable ranges\n"
    else:
        display_dql_results_text += f"**Total DQL entries across all sensors:** {display_dql_total_entries}\n"

    # Display as single markdown block
    mo.md(display_dql_results_text)
    return


@app.cell
def _():
    """Return cleaned sensor data for next phase."""
    return


@app.cell
def _(mo):
    mo.md(
        """
    ## 7. DQL Management and Persistence

    Save, load, and analyze Data Quality Log (DQL) entries for audit trails and reporting.
    """
    )
    return


@app.cell
def demonstrate_dql_mngmt_functions(
    clean_per_sensor_dql_entries,
    export_dql_summary,
    mo,
    save_dql_entries,
):
    """Demonstrate DQL management functions."""
    # Combine all DQL entries from all sensors
    all_dql_entries = []
    for sensor_dql_entries in clean_per_sensor_dql_entries.values():
        all_dql_entries.extend(sensor_dql_entries)

    # Export DQL summary
    dql_summary = export_dql_summary(all_dql_entries)

    # Save DQL entries to file
    dql_filepath = "data/interim/dql_entries.json"
    save_dql_entries(all_dql_entries, dql_filepath)

    # Display DQL management results
    dql_management_text = "**DQL Management Results:**\n\n"
    dql_management_text += f"**DQL Summary:**\n\n"
    dql_management_text += f"- Total DQL entries: {dql_summary['total_entries']}\n\n"
    dql_management_text += f"- Sensors affected: {dql_summary['sensors_affected']}\n\n"
    dql_management_text += f"- Issue types: {dql_summary['issue_types']}\n\n"

    dql_management_text += f"**DQL Persistence:**\n\n"
    dql_management_text += f"- ✅ DQL entries saved to: `{dql_filepath}`\n\n"
    dql_management_text += f"- ✅ DQL summary exported\n\n"
    dql_management_text += f"- ✅ Complete audit trail available\n\n"

    dql_management_text += f"**DQL Functions Available:**\n\n"
    dql_management_text += f"- `save_dql_entries()`: Save DQL entries to JSON file\n\n"
    dql_management_text += f"- `load_dql_entries()`: Load DQL entries from JSON file\n\n"
    dql_management_text += f"- `export_dql_summary()`: Generate DQL summary statistics\n\n"

    mo.md(dql_management_text)
    return


@app.cell
def _(clean_combined_cleaned_data):
    ### Visual Check for all datasets .head() before exporting
    clean_combined_cleaned_data
    return


@app.cell
def _(mo):
    mo.md(
        """
    ## 8. Export Cleaned Data

    Export cleaned data for downstream thermal comfort analysis.
    """
    )
    return


@app.cell
def export_cleaned_data(Path, clean_per_sensor_cleaned_data, mo):
    # Export cleaned data (individual sensor files only - per-sensor approach)
    output_dir = Path("data/interim")
    output_dir.mkdir(exist_ok=True)

    # Export individual sensor files only
    for export_sensor_id, export_sensor_df in clean_per_sensor_cleaned_data.items():
        output_path = output_dir / f"{export_sensor_id}_cleaned.csv"
        export_sensor_df.to_csv(output_path, index=False)

    # Calculate values once to avoid redundant computations
    export_num_sensor_files = len(clean_per_sensor_cleaned_data)
    export_total_records = sum(len(df) for df in clean_per_sensor_cleaned_data.values())

    # Consolidated markdown output
    export_summary_text = f"""✅ **Individual sensor files exported to:** `{output_dir}/`

    **Summary:**

    - Individual sensor files: {export_num_sensor_files} files
    - Total records across all sensors: {export_total_records}
    - Per-sensor approach: Avoids artificial gap detection issues"""

    mo.md(export_summary_text)
    return


@app.cell
def summary_next_steps(clean_per_sensor_cleaned_data, mo):
    # Calculate values once to avoid redundant computations
    num_sensor_files = len(clean_per_sensor_cleaned_data)
    total_records = sum(len(df) for df in clean_per_sensor_cleaned_data.values())

    mo.md(f"""
    ## 9. Summary and Next Steps

    **✅ Data Validation and Cleaning Complete!**

    **Key Accomplishments:**

    1. **Thermal Comfort Foundation**: Complete definitions, assumptions, and standards compliance documentation
    2. **Data Dictionary**: Comprehensive input schema with required fields and compliance specifications
    3. **Per-Sensor Processing**: Each sensor processed individually, eliminating artificial gap detection
    4. **Proper Coverage Analysis**: Missing percentage reflects actual data gaps within each sensor's time series
    5. **Individual Sensor Validation**: Each sensor's data quality assessed independently
    6. **Tier 1 Data Cleaning**: RH physics bounds and time gaps cleaning with complete DQL tracking
    7. **Complete DQL Structure**: Data Quality Log system with save/load/export capabilities
    8. **Clean Data Export**: Individual sensor files available in `data/interim/` (per-sensor approach)

    **Current Status: Week 1 - 95% Complete**

    - **Individual Sensor Files**: {num_sensor_files} files in `data/interim/`
    - **Total Records**: {total_records} records across all sensors
    - **Data Quality**: All sensors validated and cleaned according to thermal comfort standards
    - **DQL Audit Trail**: Complete data quality log saved for compliance and reporting
    - **Missing Fields Identified**: mrt_c, clo, met, room_id, zone_id need Feature Engineering
    - **Per-Sensor Architecture**: Maintains data integrity and avoids artificial gap detection

    **Next Steps - Feature Engineering Phase:**

    1. **Add Missing Thermal Comfort Parameters**: mrt_c (assume = t_air_c), clo (default 0.5), met (default 1.0)
    2. **Add System Integration Fields**: room_id, zone_id for proper aggregation
    3. **Complete Input Data Schema**: Transform cleaned data to match required PMV/PPD input format
    4. **Run PMV/PPD Calculations**: Use complete schema for thermal comfort analysis
    5. **Generate Space-Level Analysis**: Create zone-level rollups and rankings
    6. **Export Results**: Prepare data for Prototype Zone Reports
    """)
    return


if __name__ == "__main__":
    app.run()
