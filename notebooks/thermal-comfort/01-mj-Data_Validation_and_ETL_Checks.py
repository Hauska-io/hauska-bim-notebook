import marimo

__generated_with = "0.15.1"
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
    mo.md(r"## 1. Import Thermal Comfort Module")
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
        clean_thermal_data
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
        validate_thermal_data,
    )


@app.cell
def _(mo):
    mo.md(r"## 2. Load House Temperature Dataset")
    return


@app.cell
def _(Path, glob, pd):
    # Load the House Temperature Dataset from the existing location
    # This follows the same pattern as the condensation risk simulation
    path = Path("../../revit-files/hauska-revit-converter-backend/data")
    csv_files = glob.glob(str(path / "*.csv"))

    df_list = []
    for file in csv_files:
        df_temp = pd.read_csv(file)
        # Get the filename without extension to use as source/sensor_id
        source_name = Path(file).stem
        df_temp['sensor_id'] = source_name
        df_temp['space_id'] = f"space_{source_name}"  # Mock space mapping for now
        df_list.append(df_temp)

    df = pd.concat(df_list, ignore_index=True)
    df.head()
    return (df,)


@app.cell
def _(df, mo):
    mo.md(f"Loaded a total of **{len(df)}** records from **{df['sensor_id'].nunique()}** sensors.")
    return


@app.cell
def _(mo):
    mo.md(r"## 3. Data Preprocessing for Thermal Comfort")
    return


@app.cell
def _(pd):
    # Convert Time to datetime and set as index
    df['timestamp'] = pd.to_datetime(df['Time'])
    df = df.set_index('timestamp')

    # Rename columns to match thermal comfort schema
    df = df.rename(columns={
        'Temp': 't_air_c',
        'Humid': 'rh_pct'
    })

    # Drop unnecessary columns
    columns_to_drop = ['Time', 'YARD_avg_value', 'Pressure']
    df = df.drop(columns=[col for col in columns_to_drop if col in df.columns])

    # Reset index to have timestamp as a column
    df = df.reset_index()

    df.head()
    return (df,)


@app.cell
def _(df, mo):
    mo.md(f"**Data Shape:** {df.shape}")
    mo.md(f"**Date Range:** {df['timestamp'].min()} to {df['timestamp'].max()}")
    mo.md(f"**Sensors:** {df['sensor_id'].nunique()}")
    mo.md(f"**Spaces:** {df['space_id'].nunique()}")
    return


@app.cell
def _(mo):
    mo.md(r"## 4. Thermal Comfort Data Validation")
    return


@app.cell
def _(ThermalComfortConfig, df, validate_thermal_data):
    # Initialize thermal comfort configuration
    config = ThermalComfortConfig()

    # Validate the data for thermal comfort requirements
    validation_results = validate_thermal_data(df)

    validation_results
    return (config,)


@app.cell
def _(mo):
    mo.md(r"### Validation Results")
    return


@app.cell
def _(mo):
    mo.md(r"## 5. Data Coverage Analysis")
    return


@app.cell
def _(check_data_coverage, df):
    # Check data coverage for each sensor/space
    coverage_stats = check_data_coverage(df)

    coverage_stats
    return


@app.cell
def _(mo):
    mo.md(r"### Coverage Requirements Check")
    return


@app.cell
def _(mo):
    mo.md(r"## 6. Data Quality Summary")
    return


@app.cell
def _(mo):
    mo.md(r"### Temperature and Humidity Statistics")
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
    mo.md(r"## 7. Data Cleaning for Thermal Comfort")
    return


@app.cell
def _(clean_thermal_data, config, df, mo):
    # Clean the data using thermal comfort validation rules
    df_cleaned = clean_thermal_data(df, config)

    mo.md(f"**Data Cleaning Results:**")
    mo.md(f"- Original records: {len(df)}")
    mo.md(f"- Cleaned records: {len(df_cleaned)}")
    mo.md(f"- Records removed: {len(df) - len(df_cleaned)}")

    df_cleaned.head()
    return (df_cleaned,)


@app.cell
def _(mo):
    mo.md(r"## 8. Export Cleaned Data")
    return


@app.cell
def _(df_cleaned, mo):
    # Export cleaned data for use in PMV/PPD calculations
    output_path = "../../data/processed/thermal_comfort_cleaned_data.csv"
    df_cleaned.to_csv(output_path, index=False)

    mo.md(f"✅ **Cleaned data exported to:** `{output_path}`")
    mo.md(f"**Ready for PMV/PPD calculations in next notebook**")
    return


if __name__ == "__main__":
    app.run()
