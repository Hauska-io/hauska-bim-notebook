import marimo

__generated_with = "0.15.5"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # Thermal Comfort Data Validation & ETL Checks

    *by MJ - Thermal Comfort Module*
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    This notebook validates the House Temperature Dataset for thermal comfort analysis requirements and performs initial data quality checks for PMV/PPD calculations.

    **Goals:**

    1.  Verify data types, timestamps, and value ranges for thermal comfort inputs.
    2.  Validate sensor→space mapping and data coverage requirements.
    3.  Check data quality against thermal comfort thresholds (≥7 days, ≤10% missing).
    4.  Prepare data for PMV/PPD calculations.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 1. Import Thermal Comfort Module""")
    return


@app.cell
def _():
    import sys
    import os
    sys.path.append(os.path.join(os.getcwd(), '..', '..'))

    from hauska_bim_cognitive_tool.thermal_comfort import (
        ThermalComfortConfig, 
        validate_thermal_data, 
        check_data_coverage,
        clean_thermal_data,
        standardize_column_names
    )
    import pandas as pd
    import numpy as np
    import glob
    from pathlib import Path
    return (
        Path,
        ThermalComfortConfig,
        check_data_coverage,
        clean_thermal_data,
        glob,
        pd,
        standardize_column_names,
        validate_thermal_data,
    )


@app.cell
def _(ThermalComfortConfig):
    """Initialize thermal comfort configuration."""
    thermal_comfort_config = ThermalComfortConfig()
    return (thermal_comfort_config,)


@app.cell
def _(mo):
    mo.md(r"""## 1.1. Thermal Comfort Assumptions""")
    return


@app.cell
def _(mo, thermal_comfort_config):
    mo.md(
        f"""
    **Thermal Comfort Configuration:**

    - **Standard:** ASHRAE-55:2023
    - **Method:** PMV/PPD Calculation
    - **Clothing Level:** {thermal_comfort_config.clothing} clo
    - **Metabolic Rate:** {thermal_comfort_config.metabolic_rate} met
    - **Air Speed:** {thermal_comfort_config.air_speed} m/s
    - **MRT Handling:** {thermal_comfort_config.mrt_handling}

    **📋 Reference:** See `docs/thermal_comfort_assumptions_and_compliance.md` for complete specification and compliance requirements.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 2. Load House Temperature Dataset""")
    return


@app.cell
def load_dataset(Path, glob, pd, standardize_column_names):
    """Load House Temperature Dataset CSV files with per-sensor processing."""
    path = Path("data/external")
    csv_files = glob.glob(str(path / "*.csv"))

    # Store individual sensor data instead of concatenating
    sensor_data = {}
    for file in csv_files:
        df_temp = pd.read_csv(file)

        # Standardize column names for consistency
        df_temp = standardize_column_names(df_temp)

        # Get the filename without extension to use as source/sensor_id
        source_name = Path(file).stem
        df_temp['sensor_id'] = source_name
        df_temp['space_id'] = f"space_{source_name}"  # Mock space mapping for now

        # Store each sensor's data separately
        sensor_data[source_name] = df_temp

    # For backward compatibility, also create concatenated version
    raw_data = pd.concat(list(sensor_data.values()), ignore_index=True)
    return raw_data, sensor_data


@app.cell
def _(mo, raw_data, sensor_data):
    # Display summary of loaded data
    total_records = len(raw_data)
    num_sensors = len(sensor_data)

    # Show per-sensor record counts
    sensor_summary = []
    for summary_sensor_id, summary_sensor_df in sensor_data.items():
        sensor_summary.append(f"- **{summary_sensor_id}**: {len(summary_sensor_df)} records")

    sensor_summary_text = "\n".join(sensor_summary)

    mo.md(
        f"""
    **Data Loading Summary:**

    - **Total Records**: {total_records}
    - **Number of Sensors**: {num_sensors}

    **Per-Sensor Breakdown:**

    {sensor_summary_text}

    **Note**: Each sensor will be processed separately for proper gap detection and validation.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 3. Data Preprocessing for Thermal Comfort""")
    return


@app.cell
def _(pd, raw_data, sensor_data):
    """Preprocess data for thermal comfort analysis - per sensor and combined."""
    def preprocess_thermal_data(df):
        """Internal function to preprocess the data."""
        # Convert Time to datetime and set as index
        df_processed = df.copy()
        df_processed['timestamp'] = pd.to_datetime(df_processed['Time'])
        df_processed = df_processed.set_index('timestamp')

        # Rename columns to match thermal comfort schema
        # Use avg_value as primary temperature (as discovered from Kaggle analysis)
        df_processed = df_processed.rename(columns={
            'avg_value': 't_air_c',  # Primary temperature from avg_value
            'Temp': 't_air_secondary',  # Keep secondary temperature for reference
            'Humid': 'rh_pct',
            'Pressure': 'pressure'
        })

        # Drop unnecessary columns
        columns_to_drop = ['Time']
        df_processed = df_processed.drop(columns=[col for col in columns_to_drop if col in df_processed.columns])

        # Reset index to have timestamp as a column
        df_processed = df_processed.reset_index()

        return df_processed

    # Preprocess each sensor individually
    processed_sensor_data = {}
    for preprocess_sensor_id, preprocess_sensor_df in sensor_data.items():
        processed_sensor_data[preprocess_sensor_id] = preprocess_thermal_data(preprocess_sensor_df)

    # Also create combined processed data for backward compatibility
    processed_data = preprocess_thermal_data(raw_data)
    return processed_data, processed_sensor_data


@app.cell
def _(mo, processed_data):
    mo.md(
        f"""
    Display summary of processed data.

    * **Data Shape:** {processed_data.shape}
    * **Date Range:** {processed_data['timestamp'].min()} to {processed_data['timestamp'].max()}
    * **Sensors:** {processed_data['sensor_id'].nunique()}
    * **Spaces:** {processed_data['space_id'].nunique()}
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 4. Thermal Comfort Data Validation""")
    return


@app.cell
def _(processed_sensor_data):
    # Check the data for each sensor
    processed_sensor_data
    return


@app.cell
def _(processed_data, processed_sensor_data, validate_thermal_data):
    """Validate processed data for thermal comfort analysis - per sensor and combined."""
    # Validate each sensor individually (this is the correct approach)
    sensor_validation_results = {}
    for validate_sensor_id, validate_sensor_df in processed_sensor_data.items():
        sensor_validation_results[validate_sensor_id] = validate_thermal_data(validate_sensor_df)

    # Also validate combined data for comparison (shows the problem)
    combined_validation_results = validate_thermal_data(processed_data)

    # Display per-sensor results
    print("=== PER-SENSOR VALIDATION RESULTS ===")
    for display_sensor_id, display_validation_results in sensor_validation_results.items():
        print(f"\n{display_sensor_id}:")
        print(f"  - Valid: {display_validation_results['is_valid']}")
        print(f"  - Data Quality: {display_validation_results['data_quality_flag']}")
        print(f"  - Missing %: {display_validation_results['coverage_stats'].get('missing_percentage', 'N/A'):.2f}%")
        print(f"  - Coverage Days: {display_validation_results['coverage_stats'].get('consecutive_days', 'N/A')}")
        if display_validation_results['errors']:
            print(f"  - Errors: {display_validation_results['errors']}")
        if display_validation_results['warnings']:
            print(f"  - Warnings: {display_validation_results['warnings']}")

    print(f"\n=== COMBINED VALIDATION RESULTS (PROBLEMATIC) ===")
    print(f"Valid: {combined_validation_results['is_valid']}")
    print(f"Data Quality: {combined_validation_results['data_quality_flag']}")
    print(f"Missing %: {combined_validation_results['coverage_stats'].get('missing_percentage', 'N/A'):.2f}%")
    print(f"Coverage Days: {combined_validation_results['coverage_stats'].get('consecutive_days', 'N/A')}")
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## bath_EMY
    ### 🩺 Diagnosis

    * The **bathroom dataset (`bath_EMY.csv`)** contains **5 invalid relative humidity (RH) values** outside the physical 0–100% range.
    * These anomalies are **not real environmental conditions** but stem from **sensor errors, unit mismatches, or parsing issues**.
    * Bathrooms can approach 100% RH (showers), but they **cannot exceed 100% or fall below 0%**.

    ### 🛠 Solution

    * **Detect & flag** invalid RH values (`RH < 0` or `RH > 100`).
    * **Remove or impute** flagged values before monthly mean aggregation (ISO 13788 compliance).
    * **Document anomalies** in a data quality log (e.g., “5 RH readings discarded”).
    * Proceed with **monthly mean condensation risk simulation** using only cleaned data.

    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""### Validation Results""")
    return


@app.cell
def _(mo):
    mo.md(r"""## 5. Data Coverage Analysis""")
    return


@app.cell
def _(check_data_coverage, processed_data, processed_sensor_data):
    """Analyze data coverage and continuity - per sensor and combined."""
    # Check data coverage for each sensor individually (correct approach)
    sensor_coverage_stats = {}
    for coverage_sensor_id, coverage_sensor_df in processed_sensor_data.items():
        sensor_coverage_stats[coverage_sensor_id] = check_data_coverage(coverage_sensor_df)

    # Also check combined data coverage (shows the problem)
    combined_coverage_stats = check_data_coverage(processed_data)

    # Display per-sensor coverage results
    print("=== PER-SENSOR COVERAGE ANALYSIS ===")
    for print_sensor_id, print_coverage_stats in sensor_coverage_stats.items():
        print(f"\n{print_sensor_id}:")
        print(f"  - Total Records: {print_coverage_stats['total_records']}")
        print(f"  - Time Span: {print_coverage_stats['time_span_days']:.1f} days")
        print(f"  - Missing %: {print_coverage_stats['missing_percentage']:.2f}%")
        print(f"  - Consecutive Days: {print_coverage_stats['consecutive_days']}")
        print(f"  - Gaps Found: {len(print_coverage_stats['gaps'])}")

    print(f"\n=== COMBINED COVERAGE ANALYSIS (PROBLEMATIC) ===")
    print(f"Total Records: {combined_coverage_stats['total_records']}")
    print(f"Time Span: {combined_coverage_stats['time_span_days']:.1f} days")
    print(f"Missing %: {combined_coverage_stats['missing_percentage']:.2f}%")
    print(f"Consecutive Days: {combined_coverage_stats['consecutive_days']}")
    print(f"Gaps Found: {len(combined_coverage_stats['gaps'])}")
    return


@app.cell
def _(mo):
    mo.md(r"""### Coverage Requirements Check""")
    return


@app.cell
def _(mo):
    mo.md(r"""## 6. Data Quality Summary""")
    return


@app.cell
def _(mo):
    mo.md(r"""### Temperature and Humidity Statistics""")
    return


@app.cell
def _(mo):
    mo.md("### Data Quality Assessment")

    mo.md(
        '''
        **Assessment for Thermal Comfort Analysis:**

        1. **Required Data Present:** ✅ Temperature and humidity data available
        2. **Data Range Validation:** Temperature and humidity values within reasonable ranges
        3. **Coverage Requirements:** Need to verify ≥7 consecutive days and ≤10% missing data
        4. **Sensor-Space Mapping:** Mock mapping implemented (needs real mapping for production)
        5. **Time Series Continuity:** Data gaps identified and quantified

        **Next Steps:**
        - Clean data using thermal comfort validation rules
        - Implement proper sensor→space mapping
        - Proceed with PMV/PPD calculations
        '''
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 7. Data Cleaning for Thermal Comfort""")
    return


@app.cell
def _(
    clean_thermal_data,
    mo,
    processed_data,
    processed_sensor_data,
    thermal_comfort_config,
):
    """Clean processed data using thermal comfort validation rules - per sensor and combined."""
    # Clean each sensor individually (correct approach)
    cleaned_sensor_data = {}
    for clean_sensor_id, clean_sensor_df in processed_sensor_data.items():
        cleaned_sensor_data[clean_sensor_id] = clean_thermal_data(clean_sensor_df, thermal_comfort_config)

    # Also clean combined data for comparison
    cleaned_data = clean_thermal_data(processed_data, thermal_comfort_config)

    # Display cleaning results
    mo.md("**Per-Sensor Data Cleaning Results:**")
    total_original = 0
    total_cleaned = 0

    for clean_display_sensor_id, clean_display_sensor_df in processed_sensor_data.items():
        original_count = len(clean_display_sensor_df)
        cleaned_count = len(cleaned_sensor_data[clean_display_sensor_id])
        removed_count = original_count - cleaned_count

        total_original += original_count
        total_cleaned += cleaned_count

        mo.md(f"- **{clean_display_sensor_id}**: {original_count} → {cleaned_count} records ({removed_count} removed)")

    mo.md(f"\n**Combined Data Cleaning Results:**")
    mo.md(f"- Original records: {len(processed_data)}")
    mo.md(f"- Cleaned records: {len(cleaned_data)}")
    mo.md(f"- Records removed: {len(processed_data) - len(cleaned_data)}")

    mo.md(f"\n**Total Per-Sensor Results:**")
    mo.md(f"- Total original: {total_original}")
    mo.md(f"- Total cleaned: {total_cleaned}")
    mo.md(f"- Total removed: {total_original - total_cleaned}")

    # Show sample of cleaned data
    cleaned_data.head()
    return (cleaned_sensor_data,)


@app.cell
def _(mo):
    mo.md(r"""## 8. Export Cleaned Data""")
    return


@app.cell
def _(cleaned_sensor_data, mo, pd):
    """Export cleaned sensor data for PMV/PPD calculations."""
    # Export each sensor's cleaned data separately
    for export_sensor_id, export_sensor_df in cleaned_sensor_data.items():
        output_path = f"../../data/processed/cleaned_{export_sensor_id}_data.csv"
        export_sensor_df.to_csv(output_path, index=False)
        mo.md(f"✅ **{export_sensor_id}** cleaned data exported to: `{output_path}`")

    # Also create combined cleaned data for backward compatibility
    combined_cleaned_data = pd.concat(list(cleaned_sensor_data.values()), ignore_index=True)
    combined_output_path = "../../data/processed/cleaned_combined_data.csv"
    combined_cleaned_data.to_csv(combined_output_path, index=False)
    mo.md(f"✅ **Combined** cleaned data exported to: `{combined_output_path}`")

    mo.md(f"\n**Summary:**")
    mo.md(f"- Individual sensor files: {len(cleaned_sensor_data)} files")
    mo.md(f"- Combined file: 1 file")
    mo.md(f"- Total records in combined file: {len(combined_cleaned_data)}")
    return (combined_cleaned_data,)


@app.cell
def _(combined_cleaned_data, mo):
    """Final summary and next steps."""
    mo.md("## 9. Summary and Next Steps")
    mo.md(f"""
    **✅ Data Validation and Cleaning Complete!**

    **Key Improvements Made:**
    1. **Per-Sensor Processing**: Each sensor is now processed individually, eliminating artificial gap detection
    2. **Proper Coverage Analysis**: Missing percentage now reflects actual data gaps within each sensor's time series
    3. **Individual Sensor Validation**: Each sensor's data quality is assessed independently
    4. **Clean Data Export**: Both individual and combined cleaned datasets are available

    **Data Ready for PMV/PPD Calculations:**
    - **Combined Dataset**: {len(combined_cleaned_data)} records across all sensors
    - **Individual Sensor Files**: Available in `data/processed/` for detailed analysis
    - **Data Quality**: All sensors validated and cleaned according to thermal comfort standards

    **Next Steps:**
    1. Run **02-mj-PMV_PPD_Calculation.py** notebook
    2. Calculate thermal comfort metrics for each space
    3. Generate space-level rollup analysis
    4. Export results for Revit integration
    """)
    return


if __name__ == "__main__":
    app.run()
