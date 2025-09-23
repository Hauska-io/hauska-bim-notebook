import marimo

__generated_with = "0.16.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def notebook_title(mo):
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
def import_mods_lib():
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
def initialize_config(ThermalComfortConfig):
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
    mo.md(r"""## 1.2. Thermal Comfort Definitions & Terminology""")
    return


@app.cell
def definitions_terminology(mo):
    mo.md(
        r"""
    ### What is Thermal Comfort?

    **Thermal Comfort** is the condition of mind that expresses satisfaction with the thermal environment. It is influenced by:

    - **Air Temperature** (°C)
    - **Relative Humidity** (%)
    - **Air Speed** (m/s)
    - **Mean Radiant Temperature** (°C)
    - **Clothing Insulation** (clo)
    - **Metabolic Rate** (met)

    ### Key Metrics:
    - **PMV (Predicted Mean Vote)**: Index that predicts the mean value of thermal sensation votes on a 7-point scale (-3 to +3)
    - **PPD (Predicted Percentage Dissatisfied)**: Percentage of people likely to be dissatisfied with the thermal environment

    ### ASHRAE 55-2023 Standards:
    - **Comfort Zone**: PMV between -0.5 and +0.5
    - **Acceptable Range**: PPD ≤ 10%
    - **Operative Temperature**: Combined effect of air temperature and mean radiant temperature

    ### Data Requirements:
    - **Minimum Coverage**: ≥7 consecutive days
    - **Maximum Missing Data**: ≤10% of time series
    - **Sampling Frequency**: Hourly or better
    - **Data Quality**: Valid temperature (0-50°C) and humidity (0-100%) ranges
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 1.3 Data Dictionary""")
    return


@app.cell
def data_dictionary(mo):
    mo.md(
        r"""
    ### House Temperature Dataset Schema

    **Source Files:** `data/external/*.csv`

            | Column Name | Data Type | Description | Units | Validation Rules |
            |-------------|-----------|-------------|-------|------------------|
            | `Time` | datetime | Timestamp of measurement | - | Required, valid datetime |
            | `avg_value` | float | Primary temperature reading | °C | 0-50°C range |
            | `Temp` | float | Secondary temperature reading | °C | 0-50°C range |
            | `Humid` | float | Relative humidity | % | 0-100% range |
            | `Pressure` | float | Atmospheric pressure | Pa | >0 range |

    ### Processed Data Schema

            **After Preprocessing:**

            | Column Name | Data Type | Description | Units | Source |
            |-------------|-----------|-------------|-------|--------|
            | `timestamp` | datetime | Standardized timestamp | - | `Time` column |
            | `t_air_c` | float | Primary air temperature | °C | `avg_value` column |
            | `t_air_secondary` | float | Secondary air temperature | °C | `Temp` column |
            | `rh_pct` | float | Relative humidity percentage | % | `Humid` column |
            | `pressure` | float | Atmospheric pressure | Pa | `Pressure` column |
            | `sensor_id` | string | Sensor identifier | - | Filename |
            | `space_id` | string | Space identifier | - | Generated mapping |

    ### Data Quality Flags

            | Flag | Value | Description |
            |------|-------|-------------|
            | `data_quality_flag` | `sufficient` | Meets all requirements (≥7 days, ≤10% missing) |
            | `data_quality_flag` | `insufficient` | Fails one or more requirements |
            | `is_valid` | `True/False` | Overall validation status |

    ### Coverage Statistics

            | Metric | Description | Threshold |
            |--------|-------------|-----------|
            | `consecutive_days` | Days of continuous data | ≥7 days |
            | `missing_percentage` | % of missing data points | ≤10% |
            | `total_records` | Total number of records | - |
            | `time_span_days` | Total time span | - |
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
def unprocessed_data_summary(mo, raw_data, sensor_data):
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
    mo.md(r"""### Visual Check of Each Dataset""")
    return


@app.cell
def visual_check_dataset(sensor_data):
    sensor_data
    return


@app.cell
def _(mo):
    mo.md(r"""## 3. Data Preprocessing for Thermal Comfort""")
    return


@app.cell
def preprocess_thermal_data(pd, raw_data, sensor_data):
    """Preprocess data for thermal comfort analysis - per sensor and combined."""
    def preprocess_thermal_data(df):
        """Internal function to preprocess the data."""
        # Convert Time to datetime and set as index
        df_processed = df.copy()
        df_processed['timestamp'] = pd.to_datetime(df_processed['Time'])
        df_processed = df_processed.sort_values('timestamp')  # Sort by timestamp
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
def processed_data_summary(mo, processed_data):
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
    mo.md(r"""## 4. Data Quality Summary""")
    return


@app.cell
def comprehensive_data_quality_summary(
    ThermalComfortConfig,
    check_data_coverage,
    processed_sensor_data,
    validate_thermal_data,
):
    """Comprehensive data quality assessment combining validation, coverage analysis, and quality metrics."""

    print("=" * 60)
    print("COMPREHENSIVE DATA QUALITY SUMMARY")
    print("=" * 60)

    # Initialize results storage
    sensor_validation_results = {}
    sensor_coverage_stats = {}
    quality_metrics = {}

    # Process each sensor
    for quality_sensor_id, quality_sensor_df in processed_sensor_data.items():
        print(f"\n--- Processing {quality_sensor_id} ---")

        # 1. Data Validation
        validation_results = validate_thermal_data(quality_sensor_df)
        sensor_validation_results[quality_sensor_id] = validation_results

        # 2. Data Coverage Analysis
        coverage_stats = check_data_coverage(quality_sensor_df)
        sensor_coverage_stats[quality_sensor_id] = coverage_stats

        # 3. Quality Metrics Calculation
        quality_metrics[quality_sensor_id] = {
            'total_records': len(quality_sensor_df),
            'time_span_days': coverage_stats['time_span_days'],
            'missing_percentage': coverage_stats['missing_percentage'],
            'consecutive_days': coverage_stats['consecutive_days'],
            'is_valid': validation_results['is_valid'],
            'data_quality_flag': validation_results['data_quality_flag'],
            'errors_count': len(validation_results['errors']),
            'warnings_count': len(validation_results['warnings']),
            'meets_coverage_requirements': (
                coverage_stats['consecutive_days'] >= ThermalComfortConfig.MIN_COVERAGE_DAYS and
                coverage_stats['missing_percentage'] <= ThermalComfortConfig.MAX_MISSING_PERCENTAGE
            )
        }
    return quality_metrics, sensor_validation_results


@app.cell
def detailed_quality_assessment(
    ThermalComfortConfig,
    quality_metrics,
    sensor_validation_results,
):
    """Display detailed quality assessment results."""

    print("\n" + "=" * 60)
    print("DETAILED QUALITY ASSESSMENT")
    print("=" * 60)

    # Display per-sensor results
    print(f"\n📊 PER-SENSOR QUALITY METRICS:")
    print(f"{'Sensor':<12} {'Records':<8} {'Days':<6} {'Missing%':<9} {'Consec':<7} {'Quality':<12} {'Status':<6}")
    print("-" * 70)

    assessment_passing_sensors = 0
    assessment_total_sensors = len(quality_metrics)

    for assessment_sensor_id, assessment_metrics in quality_metrics.items():
        status = "✅ PASS" if assessment_metrics['meets_coverage_requirements'] and assessment_metrics['is_valid'] else "❌ FAIL"
        quality_flag = assessment_metrics['data_quality_flag']

        print(f"{assessment_sensor_id:<12} {assessment_metrics['total_records']:<8} {assessment_metrics['time_span_days']:<6.1f} "
              f"{assessment_metrics['missing_percentage']:<8.2f}% {assessment_metrics['consecutive_days']:<7.1f} "
              f"{quality_flag:<12} {status:<6}")

        if assessment_metrics['meets_coverage_requirements'] and assessment_metrics['is_valid']:
            assessment_passing_sensors += 1

    # Overall summary
    print(f"\n📈 OVERALL SUMMARY:")
    print(f"✅ Sensors passing quality requirements: {assessment_passing_sensors}/{assessment_total_sensors}")
    print(f"📋 Quality threshold: ≥{ThermalComfortConfig.MIN_COVERAGE_DAYS} days, ≤{ThermalComfortConfig.MAX_MISSING_PERCENTAGE}% missing")

    # Detailed error/warning analysis
    print(f"\n🔍 DETAILED ANALYSIS:")
    for assessment_sensor_id, assessment_validation in sensor_validation_results.items():
        if assessment_validation['errors'] or assessment_validation['warnings']:
            print(f"\n{assessment_sensor_id}:")
            if assessment_validation['errors']:
                print(f"  ❌ Errors: {assessment_validation['errors']}")
            if assessment_validation['warnings']:
                print(f"  ⚠️  Warnings: {assessment_validation['warnings']}")
    return


@app.cell
def final_quality_recommendations(quality_metrics):
    """Generate final recommendations based on quality assessment."""

    print("\n" + "=" * 60)
    print("FINAL QUALITY RECOMMENDATIONS")
    print("=" * 60)

    # Calculate overall quality score
    passing_sensors = sum(1 for metrics in quality_metrics.values() 
                         if metrics['meets_coverage_requirements'] and metrics['is_valid'])
    total_sensors = len(quality_metrics)
    quality_score = (passing_sensors / total_sensors) * 100

    print(f"\n🎯 OVERALL QUALITY SCORE: {quality_score:.1f}% ({passing_sensors}/{total_sensors} sensors)")

    # Determine quality grade
    if quality_score >= 90:
        grade = "A"
        grade_desc = "Excellent"
    elif quality_score >= 80:
        grade = "B"
        grade_desc = "Good"
    elif quality_score >= 70:
        grade = "C"
        grade_desc = "Fair"
    elif quality_score >= 60:
        grade = "D"
        grade_desc = "Poor"
    else:
        grade = "F"
        grade_desc = "Insufficient"

    print(f"📊 QUALITY GRADE: {grade} ({grade_desc})")

    # Generate recommendations
    print(f"\n📋 RECOMMENDATIONS:")

    if quality_score >= 80:
        print("✅ Data quality is sufficient for thermal comfort analysis")
        print("✅ Proceed to Feature Engineering phase")
        print("✅ Add thermal comfort parameters (clothing, metabolic rate, air speed, MRT)")
    else:
        print("⚠️  Data quality needs improvement before thermal comfort analysis")
        print("⚠️  Address the following issues:")

        # Identify specific issues
        for recommendation_sensor_id, recommendation_metrics in quality_metrics.items():
            if not recommendation_metrics['meets_coverage_requirements'] or not recommendation_metrics['is_valid']:
                print(f"   - {recommendation_sensor_id}: {recommendation_metrics['data_quality_flag']}")
                if recommendation_metrics['missing_percentage'] > 10:
                    print(f"     * High missing percentage: {recommendation_metrics['missing_percentage']:.2f}%")
                if recommendation_metrics['consecutive_days'] < 7:
                    print(f"     * Insufficient consecutive days: {recommendation_metrics['consecutive_days']:.1f}")

    print(f"\n🚀 NEXT STEPS:")
    print("1. Complete Feature Engineering phase")
    print("2. Add thermal comfort parameters to data pipeline")
    print("3. Proceed to PMV/PPD calculations")
    print("4. Generate thermal comfort analysis")
    return


@app.cell
def _(mo):
    mo.md(r"""## 5. Data Cleaning for Thermal Comfort""")
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ### Data Cleaning Playbook

    #### Tier 1 — Basic (do this now)

    * **RH physics bounds:** keep 0–100%; cap `>100 → 100`; fix/clip or interpolate `<0`; **log every change**.
    * **Time gaps:** reindex to hourly (if you need hourly views), interpolate short gaps, **flag imputed** rows.
    * **Data Quality Log (DQL):** one row per change/flag: `timestamp, feature, original_value, cleaned_value, issue_type`. <sub>Why: Matches our DS preprocessing/anomaly removal scope and MVP validation & traceability requirements.</sub>

    #### Tier 2 — Comfort-aware (add when ready)

    * **Humidity-ratio guardrail:** compute `w`; if outside ASHRAE-55 envelope for your method, reduce RH just enough to bring it inside; **log** (flag-only is acceptable).
    * **PMV/Adaptive flags for temperature:** **don’t cap** temperature; **flag** readings outside your chosen ASHRAE-55 comfort zone (given met/clo/air speed). Keep raw values for audit. <sub>Why: Comfort checks layered on top of Tier 1 without overcomplicating MVP.</sub>

    ##### Quick checklist

    * [ ] RH clipped to $0,100$ with logs
    * [ ] Interpolate isolated RH < 0; cap edge/long runs to 0; log
    * [ ] Reindex to 1 h if needed; interpolate short gaps; flag imputed
    * [ ] DQL saved alongside cleaned CSV
    * [ ] (Optional) Compute humidity ratio; flag/cap to comfort envelope; log
    * [ ] (Optional) PMV/adaptive comfort flags for temperature; log
    """
    )
    return


@app.cell
def _(clean_thermal_data, processed_sensor_data, thermal_comfort_config):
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
def _(clean_thermal_data, processed_data, thermal_comfort_config):
    """Clean combined data for comparison."""
    # Also clean combined data for comparison
    clean_combined_cleaned_data, clean_combined_dql_entries = clean_thermal_data(processed_data, thermal_comfort_config)
    return (clean_combined_cleaned_data,)


@app.cell
def _(clean_per_sensor_cleaned_data, mo, processed_sensor_data):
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
    display_per_sensor_results_text += f"\n**Total Per-Sensor Results:**\n"
    display_per_sensor_results_text += f"- Total original: {display_per_sensor_total_original}\n"
    display_per_sensor_results_text += f"- Total cleaned: {display_per_sensor_total_cleaned}\n"
    display_per_sensor_results_text += f"- Total removed: {display_per_sensor_total_original - display_per_sensor_total_cleaned}\n"

    # Display as single markdown block
    mo.md(display_per_sensor_results_text)
    return


@app.cell
def _(clean_combined_cleaned_data, mo, processed_data):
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
def _(clean_per_sensor_dql_entries, mo):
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
    mo.md(r"""## 6. Export Cleaned Data""")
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
    mo.md("## 7. Summary and Next Steps")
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
