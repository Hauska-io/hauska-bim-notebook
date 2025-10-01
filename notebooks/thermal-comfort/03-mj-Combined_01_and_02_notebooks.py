import marimo

__generated_with = "0.16.3"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""# Combined the 01 and 02 notebooks""")
    return


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Thermal Comfort Data Validation and ETL Checks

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

    import sys
    import os
    sys.path.append(os.path.join(os.getcwd(), '..', '..'))

    from hauska_bim_cognitive_tool.thermal_comfort import (
        calculate_pmv,
        calculate_ppd,
        calculate_space_rollups,
        classify_comfort_band,
        plot_comfort_analysis,
        plot_comfort_distribution,
        plot_space_comparison
    )

    # Configure logging
    logger.remove()
    logger.add(lambda msg: print(msg, end=""), level="INFO")
    return (
        Path,
        ThermalComfortConfig,
        calculate_pmv,
        calculate_ppd,
        calculate_space_rollups,
        classify_comfort_band,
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
        r"""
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
        r"""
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
        r"""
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
        r"""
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
        r"""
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
        r"""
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
def display_per_sensor_cleaning_results(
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
def _(mo):
    mo.md(
        r"""
    ## 7. DQL Management and Persistence

    Save, load, and analyze Data Quality Log (DQL) entries for audit trails and reporting.
    """
    )
    return


@app.cell
def demonstrate_dql_mngmt(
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
        r"""
        ## 8. Export Cleaned Data

        Export cleaned data for downstream thermal comfort analysis.
    """
    )
    return


@app.cell
def _(Path, clean_per_sensor_cleaned_data, mo):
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
def _(mo):
    mo.md(r"""## PMV/PPD Thermal Comfort Calculations""")
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    This section continues the thermal comfort analysis workflow from the data validation notebook, implementing the Feature Engineering phase and core PMV/PPD calculations using Fanger's equations and ASHRAE 55 standards.

    **Goals**

    1. **Feature Engineering**: Add missing thermal comfort parameters (mrt_c, clo, met) and system integration fields (room_id, zone_id)
    2. **Complete Input Data Schema**: Transform cleaned data to match required PMV/PPD input format
    3. **Calculate PMV/PPD Metrics**: Use complete schema for thermal comfort analysis using Fanger's equations
    4. **Generate Space-Level Analysis**: Create zone-level rollups and rankings for comfort assessment
    5. **Create Visualizations**: Generate thermal comfort charts and analysis plots
    6. **Export Prototype Zone Reports**: Prepare data for stakeholder validation and prototype demonstration

    **Context**: 

    This notebook completes Week 1 deliverables by implementing PMV/PPD calculations on the cleaned data from the previous notebook, focusing on prototype zone reports for stakeholder validation.
    """
    )
    return


@app.cell
def _(Path, mo, pd):
    # Load individual sensor files (per-sensor approach)
    load_cleaned_data_dir = Path("data/interim")
    load_cleaned_sensor_files = list(load_cleaned_data_dir.glob("*_cleaned.csv"))

    if load_cleaned_sensor_files:
        # Load and combine sensor files
        load_cleaned_sensor_dataframes = []
        load_cleaned_sensor_ids = []

        for load_cleaned_sensor_file in load_cleaned_sensor_files:
            try:
                load_cleaned_sensor_df = pd.read_csv(load_cleaned_sensor_file)
                load_cleaned_sensor_id = load_cleaned_sensor_file.stem.replace("_cleaned", "")
                load_cleaned_sensor_df['sensor_id'] = load_cleaned_sensor_id
                load_cleaned_sensor_dataframes.append(load_cleaned_sensor_df)
                load_cleaned_sensor_ids.append(load_cleaned_sensor_id)
            except Exception as e:
                mo.md(f"⚠️ Failed to load {load_cleaned_sensor_file.name}: {str(e)}")
                continue

        if load_cleaned_sensor_dataframes:
            # Combine all sensor data
            load_cleaned_df = pd.concat(load_cleaned_sensor_dataframes, ignore_index=True)
            load_cleaned_df = load_cleaned_df.sort_values('timestamp').reset_index(drop=True)

            print(f"✅ Loaded {len(load_cleaned_df)} records from {len(load_cleaned_sensor_dataframes)} sensors")
            print(f"Sensors: {load_cleaned_sensor_ids}")
            print(f"Date range: {load_cleaned_df['timestamp'].min()} to {load_cleaned_df['timestamp'].max()}")

            # Check required fields
            load_cleaned_required_fields = ['timestamp', 't_air_c', 'rh_pct', 'sensor_id']
            load_cleaned_missing_fields = [field for field in load_cleaned_required_fields if field not in load_cleaned_df.columns]
            if load_cleaned_missing_fields:
                print(f"⚠️ Missing fields: {load_cleaned_missing_fields}")
            else:
                print(f"✅ All required fields present")
        else:
            print("❌ No valid sensor files could be loaded")
            load_cleaned_df = pd.DataFrame()
    else:
        print("❌ No cleaned sensor files found. Please run the data validation notebook first.")
        load_cleaned_df = pd.DataFrame()

    load_cleaned_df.head()
    return (load_cleaned_df,)


@app.cell
def _(mo):
    mo.md(r"""## 3. Feature Engineering""")
    return


@app.cell
def _(load_cleaned_df):
    if len(load_cleaned_df) > 0:
        print("===Feature Engineering")
        print("Adding missing thermal comfort parameters:")

        # 1. Add mrt_c (assume = air temperature for now)
        load_cleaned_df['mrt_c'] = load_cleaned_df['t_air_c']

        # 2. Add default clothing insulation (clo)
        load_cleaned_df['clo'] = 0.5  # Default office clothing

        # 3. Dynamic met based on actual sensor names
        def get_met_by_space_type(sensor_id):
            if sensor_id == 'bath_EMY':
                return 1.0  # Sedentary, bathroom use
            elif sensor_id == 'GARG_EMY':
                return 1.2  # Light activity, garage work
            elif sensor_id == 'KZNA_EMY':
                return 1.4  # Moderate activity, kitchen work
            elif sensor_id == 'OFFC_EMY':
                return 1.0  # Sedentary office work
            elif sensor_id == 'YARD_EMY':
                return 1.6  # Higher activity, outdoor spaces
            elif sensor_id in ['YPN_EMY', 'YPN2_EMY', 'YPN3_EMY']:
                return 1.0  # Sedentary, bedroom use
            else:
                return 1.2  # Default moderate activity

        load_cleaned_df['met'] = load_cleaned_df['sensor_id'].apply(get_met_by_space_type)

        # 4. Add system integration fields
        load_cleaned_df['room_id'] = load_cleaned_df['sensor_id']
        load_cleaned_df['zone_id'] = load_cleaned_df['sensor_id']

        # Display feature engineering results
        print(f"""
        ✅ Feature Engineering Complete:

        - mrt_c: Added (assumed = air temperature)
        - clo: Default office clothing (0.5 clo)
        - met: Dynamic based on actual sensor names (1.0-1.6 met)
        - room_id: Added (using sensor_id)
        - zone_id: Added (using sensor_id)

        Sample of Engineered Features:
        """)

        sample_cols = ['sensor_id', 't_air_c', 'mrt_c', 'clo', 'met', 'room_id', 'zone_id']
        print(load_cleaned_df[sample_cols].head())

    else:
        print("❌ No data available for feature engineering")
    return


@app.cell
def _(mo):
    mo.md(r"""## 4. Complete Input Data Schema""")
    return


@app.cell
def _(load_cleaned_df, pd):
    if len(load_cleaned_df) > 0:
        print("=== Schema Validation and Preparation ===")

        # Define required schema for PMV/PPD calculations
        schema_required_fields = [
            'timestamp', 't_air_c', 'rh_pct', 'mrt_c', 'clo', 'met', 'sensor_id'
        ]

        # Check schema completeness
        schema_missing_fields = [field for field in schema_required_fields if field not in load_cleaned_df.columns]
        schema_present_fields = [field for field in schema_required_fields if field in load_cleaned_df.columns]

        if not schema_missing_fields:
            print("✅ Schema Complete - All required fields present")
        else:
            print(f"⚠️ Missing Fields: {schema_missing_fields}")

        # Display schema summary
        print("\nSchema Summary:")
        print(f"- Total Records: {len(load_cleaned_df)}")
        print(f"- Required Fields: {len(schema_required_fields)}")
        print(f"- Present Fields: {len(schema_present_fields)}")
        print(f"- Missing Fields: {len(schema_missing_fields)}")

        # Fix timestamp data type if needed
        if not pd.api.types.is_datetime64_any_dtype(load_cleaned_df['timestamp']):
            print("Converting timestamp to datetime format...")
            load_cleaned_df['timestamp'] = pd.to_datetime(load_cleaned_df['timestamp'])
            print("✅ Timestamp converted to datetime")

        # Validate data types
        print("\nData Type Validation:")

        # Check timestamp
        timestamp_valid = pd.api.types.is_datetime64_any_dtype(load_cleaned_df['timestamp'])
        print(f"- timestamp: {'✅ Valid' if timestamp_valid else '⚠️ Not datetime'}")

        # Check numeric fields
        schema_numeric_fields = ['t_air_c', 'rh_pct', 'mrt_c', 'clo', 'met']
        for field in schema_numeric_fields:
            if field in load_cleaned_df.columns:
                is_numeric = pd.api.types.is_numeric_dtype(load_cleaned_df[field])
                print(f"- {field}: {'✅ Numeric' if is_numeric else '⚠️ Not numeric'}")

        # Show sample of complete schema
        print("\nSample of Complete Schema:")
        schema_cols = [col for col in schema_required_fields if col in load_cleaned_df.columns]
        print(load_cleaned_df[schema_cols].head())

    else:
        print("❌ No data available for schema validation")
    return


@app.cell
def _(mo):
    mo.md(r"""## 5. Calculate PMV/PPD Metrics""")
    return


@app.cell
def _(
    calculate_pmv,
    calculate_ppd,
    classify_comfort_band,
    load_cleaned_df,
    pd,
):
    if len(load_cleaned_df) > 0:
        # Calculate PMV using engineered features from DataFrame
        pmv = calculate_pmv(
            t_air=load_cleaned_df['t_air_c'],
            rh=load_cleaned_df['rh_pct'],
            air_speed=0.1,  # Default air speed
            mrt=load_cleaned_df['mrt_c'],
            clothing=load_cleaned_df['clo'],  # Use engineered clo values
            metabolic_rate=load_cleaned_df['met']  # Use engineered met values
        )

        # Calculate PPD
        ppd = calculate_ppd(pmv)

        # Classify comfort bands
        comfort_band = classify_comfort_band(pmv)

        # Add results to DataFrame
        df_with_comfort = load_cleaned_df.copy()
        df_with_comfort['pmv'] = pmv
        df_with_comfort['ppd_pct'] = ppd
        df_with_comfort['comfort_band'] = comfort_band

        print(f"✅ PMV/PPD calculations completed for {len(df_with_comfort)} records")
        print("Using engineered features:** clo and met values from DataFrame")

        # Show sample results
        df_with_comfort[['timestamp', 'sensor_id', 't_air_c', 'rh_pct', 'clo', 'met', 'pmv', 'ppd_pct', 'comfort_band']].head()
    else:
        print("❌ **No data available for PMV/PPD calculations**")
        df_with_comfort = pd.DataFrame()
    return (df_with_comfort,)


@app.cell
def _(mo):
    mo.md(r"""## 6. Comfort Analysis Results""")
    return


@app.cell
def _(df_with_comfort):
    if len(df_with_comfort) > 0:
        print("Overall Comfort Statistics")

        # Calculate overall statistics
        mean_pmv = df_with_comfort['pmv'].mean()
        mean_ppd = df_with_comfort['ppd_pct'].mean()
        comfort_pct = (df_with_comfort['comfort_band'] == 'comfortable').mean() * 100

        print(f"* Mean PMV: {mean_pmv:.2f}")
        print(f"* Mean PPD: {mean_ppd:.1f}%")
        print(f"* Comfortable Percentage: {comfort_pct:.1f}%\n\n")

        # PMV distribution
        print("PMV Distribution")
        pmv_counts = df_with_comfort['comfort_band'].value_counts()
        print(pmv_counts)
    else:
        print("❌ No comfort analysis results available")
    return


@app.cell
def _(mo):
    mo.md(r"""## 7. Space-Level Rollup Analysis""")
    return


@app.cell
def _(calculate_space_rollups, df_with_comfort, pd):
    if len(df_with_comfort) > 0 and 'sensor_id' in df_with_comfort.columns:
        # Calculate rollups for each sensor (using sensor_id as space_id for now)
        rollups = []

        for space_id in df_with_comfort['sensor_id'].unique():
            space_data = df_with_comfort[df_with_comfort['sensor_id'] == space_id]
            rollup = calculate_space_rollups(space_data)
            rollup['space_id'] = space_id
            rollups.append(rollup)

        # Create rollups DataFrame
        rollups_df = pd.DataFrame(rollups)

        print("Space-Level Comfort Rankings")
        print("Ranked by Mean PMV (closer to 0 is better):\n\n")

        # Sort by mean PMV (closer to 0 is better)
        rollups_sorted = rollups_df.sort_values('mean_pmv', key=abs)
        rollups_sorted_df = rollups_sorted[['space_id', 'mean_pmv', 'mean_ppd', 'comfort_percentage', 'sample_count']]
        print(rollups_sorted_df.head())
    else:
        print("❌ No space-level analysis available")
        rollups_df = pd.DataFrame()
        rollups_sorted = pd.DataFrame()
    return


@app.cell
def _(mo):
    mo.md(r"""## 8. Export Results for Prototype Zone Reports""")
    return


@app.cell
def _(df_with_comfort):
    if len(df_with_comfort) > 0:
        print("📤 Preparing thermal comfort data for per-sensor export...")

        # Prepare data for export according to the defined schema
        export_thermal_comfort_df = df_with_comfort.copy()

        # Add required fields for the CSV/API schema
        export_thermal_comfort_df['project_id'] = 'hauska_bim_project'
        export_thermal_comfort_df['space_id'] = export_thermal_comfort_df['sensor_id']  # Using sensor_id as space_id for now
        export_thermal_comfort_df['space_name'] = export_thermal_comfort_df['sensor_id']  # Using sensor_id as name for now
        export_thermal_comfort_df['ts_start'] = export_thermal_comfort_df['timestamp']
        export_thermal_comfort_df['ts_end'] = export_thermal_comfort_df['timestamp']  # Same as start for point measurements
        export_thermal_comfort_df['air_speed_ms'] = 0.1  # Default air speed
        export_thermal_comfort_df['sample_count'] = 1
        export_thermal_comfort_df['data_quality_flag'] = 'sufficient'
        export_thermal_comfort_df['data_path_version'] = 'v1.0'
        export_thermal_comfort_df['run_id'] = 'thermal_comfort_analysis_001'

        # Select and order columns according to schema
        export_thermal_comfort_schema_columns = [
            'project_id', 'space_id', 'space_name', 'ts_start', 'ts_end',
            't_air_c', 'rh_pct', 'air_speed_ms', 'mrt_c', 'clo', 'met',
            'pmv', 'ppd_pct', 'comfort_band', 'sample_count',
            'data_quality_flag', 'data_path_version', 'run_id', 'sensor_id'
        ]

        export_thermal_comfort_df = export_thermal_comfort_df[export_thermal_comfort_schema_columns]

        # Export separate files per sensor
        export_thermal_comfort_exported_files = []
        export_thermal_comfort_total_records = 0

        for export_thermal_comfort_sensor_id in export_thermal_comfort_df['sensor_id'].unique():
            export_thermal_comfort_sensor_data = export_thermal_comfort_df[export_thermal_comfort_df['sensor_id'] == export_thermal_comfort_sensor_id]
            export_thermal_comfort_output_path = f"data/processed/{export_thermal_comfort_sensor_id}_thermal_comfort.csv"
            export_thermal_comfort_sensor_data.to_csv(export_thermal_comfort_output_path, index=False)

            export_thermal_comfort_exported_files.append(export_thermal_comfort_output_path)
            export_thermal_comfort_total_records += len(export_thermal_comfort_sensor_data)

            print(f"✅ {export_thermal_comfort_sensor_id}: {len(export_thermal_comfort_sensor_data):,} records → {export_thermal_comfort_output_path}")

        print(f"\n📊 Export Summary:")
        print(f"   - Files exported: {len(export_thermal_comfort_exported_files)}")
        print(f"   - Total records: {export_thermal_comfort_total_records:,}")
        print(f"   - Run ID: thermal_comfort_analysis_001")
        print(f"   - Schema columns: {len(export_thermal_comfort_schema_columns)}")

        # Show sample of exported data (first sensor)
        if len(export_thermal_comfort_exported_files) > 0:
            export_thermal_comfort_first_sensor = export_thermal_comfort_df['sensor_id'].iloc[0]
            export_thermal_comfort_sample_data = export_thermal_comfort_df[export_thermal_comfort_df['sensor_id'] == export_thermal_comfort_first_sensor]
            print(f"\n📋 Sample data from {export_thermal_comfort_first_sensor}:")
            export_thermal_comfort_sample_data.head()
    else:
        print("❌ No results to export")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
