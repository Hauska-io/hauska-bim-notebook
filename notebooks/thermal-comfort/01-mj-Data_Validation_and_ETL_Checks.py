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
def _(mo):
    mo.md(r"""## 1.1. Thermal Comfort Assumptions""")
    return


@app.cell
def _(config, mo):
    mo.md(
        f"""
    Display thermal comfort assumptions being used.

    config = ThermalComfortConfig()

    **Thermal Comfort Configuration:**

    - **Standard:** ASHRAE-55:2023
    - **Method:** PMV/PPD Calculation
    - **Clothing Level:** {config.clothing} clo
    - **Metabolic Rate:** {config.metabolic_rate} met
    - **Air Speed:** {config.air_speed} m/s
    - **MRT Handling:** {config.mrt_handling}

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
    """Load and combine House Temperature Dataset CSV files with column standardization."""
    path = Path("data/external")
    csv_files = glob.glob(str(path / "*.csv"))

    df_list = []
    for file in csv_files:
        df_temp = pd.read_csv(file)

        # Standardize column names for consistency
        df_temp = standardize_column_names(df_temp)

        # Get the filename without extension to use as source/sensor_id
        source_name = Path(file).stem
        df_temp['sensor_id'] = source_name
        df_temp['space_id'] = f"space_{source_name}"  # Mock space mapping for now
        df_list.append(df_temp)

    raw_data = pd.concat(df_list, ignore_index=True)
    return (raw_data,)


@app.cell
def _(mo, raw_data):
    mo.md(
        f"""
    Display summary of loaded data.

    Loaded a total of **{len(raw_data)}** records from **{raw_data['sensor_id'].nunique()}** sensors."
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 3. Data Preprocessing for Thermal Comfort""")
    return


@app.cell
def _(pd, raw_data):
    """Preprocess raw data for thermal comfort analysis."""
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

    # Apply preprocessing
    processed_data = preprocess_thermal_data(raw_data)
    return (processed_data,)


@app.cell
def _(processed_data):
    processed_data.head()
    return


@app.cell
def _(processed_data):
    processed_data.columns.to_list()
    return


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
def _(ThermalComfortConfig, processed_data, validate_thermal_data):
    """Validate processed data for thermal comfort analysis."""
    # Initialize thermal comfort configuration
    config = ThermalComfortConfig()

    # Validate the data for thermal comfort requirements
    validation_results = validate_thermal_data(processed_data)

    validation_results
    return (config,)


@app.cell
def _(mo):
    mo.md(r"""### Validation Results""")
    return


@app.cell
def _(mo):
    mo.md(r"""## 5. Data Coverage Analysis""")
    return


@app.cell
def _(check_data_coverage, processed_data):
    """Analyze data coverage and continuity."""
    # Check data coverage for each sensor/space
    coverage_stats = check_data_coverage(processed_data)

    coverage_stats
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
def _(clean_thermal_data, config, mo, processed_data):
    """Clean processed data using thermal comfort validation rules."""
    # Clean the data using thermal comfort validation rules
    cleaned_data = clean_thermal_data(processed_data, config)

    mo.md(f"**Data Cleaning Results:**")
    mo.md(f"- Original records: {len(processed_data)}")
    mo.md(f"- Cleaned records: {len(cleaned_data)}")
    mo.md(f"- Records removed: {len(processed_data) - len(cleaned_data)}")

    cleaned_data.head()
    return (cleaned_data,)


@app.cell
def _(mo):
    mo.md(r"""## 8. Export Cleaned Data""")
    return


@app.cell
def _(cleaned_data, mo):
    """Export cleaned data for use in PMV/PPD calculations."""
    # Export cleaned data for use in PMV/PPD calculations
    output_path = "../../data/processed/thermal_comfort_cleaned_data.csv"
    cleaned_data.to_csv(output_path, index=False)

    mo.md(f"✅ **Cleaned data exported to:** `{output_path}`")
    mo.md(f"**Ready for PMV/PPD calculations in next notebook**")
    return


if __name__ == "__main__":
    app.run()
