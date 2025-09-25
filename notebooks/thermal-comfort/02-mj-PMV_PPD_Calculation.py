import marimo

__generated_with = "0.16.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        """
    # PMV/PPD Thermal Comfort Calculations

    *by MJ - Thermal Comfort Module*
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    This notebook continues the thermal comfort analysis workflow from the data validation notebook, implementing the Feature Engineering phase and core PMV/PPD calculations using Fanger's equations and ASHRAE 55 standards.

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
def _(mo):
    mo.md("""## 1. Import Thermal Comfort Module""")
    return


@app.cell
def _():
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
    import pandas as pd
    import numpy as np
    from pathlib import Path
    return (
        Path,
        calculate_pmv,
        calculate_ppd,
        calculate_space_rollups,
        classify_comfort_band,
        pd,
        plot_comfort_analysis,
        plot_comfort_distribution,
        plot_space_comparison,
    )


@app.cell
def _(mo):
    mo.md("""## 2. Load Cleaned Data""")
    return


@app.cell
def _(Path, mo, pd):
    # Load individual sensor files (per-sensor approach)
    data_dir = Path("data/interim")
    sensor_files = list(data_dir.glob("*_cleaned.csv"))

    if sensor_files:
        # Load and combine sensor files
        sensor_dataframes = []
        sensor_ids = []

        for sensor_file in sensor_files:
            try:
                sensor_df = pd.read_csv(sensor_file)
                sensor_id = sensor_file.stem.replace("_cleaned", "")
                sensor_df['sensor_id'] = sensor_id
                sensor_dataframes.append(sensor_df)
                sensor_ids.append(sensor_id)
            except Exception as e:
                mo.md(f"⚠️ Failed to load {sensor_file.name}: {str(e)}")
                continue

        if sensor_dataframes:
            # Combine all sensor data
            df = pd.concat(sensor_dataframes, ignore_index=True)
            df = df.sort_values('timestamp').reset_index(drop=True)

            print(f"✅ Loaded {len(df)} records from {len(sensor_dataframes)} sensors")
            print(f"Sensors: {sensor_ids}")
            print(f"Date range: {df['timestamp'].min()} to {df['timestamp'].max()}")

            # Check required fields
            required_fields = ['timestamp', 't_air_c', 'rh_pct', 'sensor_id']
            missing_fields = [field for field in required_fields if field not in df.columns]
            if missing_fields:
                print(f"⚠️ Missing fields: {missing_fields}")
            else:
                print(f"✅ All required fields present")
        else:
            print("❌ No valid sensor files could be loaded")
            df = pd.DataFrame()
    else:
        print("❌ No cleaned sensor files found. Please run the data validation notebook first.")
        df = pd.DataFrame()

    df.head()
    return (df,)


@app.cell
def _(mo):
    mo.md(r"""## 3. Feature Engineering""")
    return


@app.cell
def _(df):
    if len(df) > 0:
        print("===Feature Engineering")
        print("Adding missing thermal comfort parameters:")

        # 1. Add mrt_c (assume = air temperature for now)
        df['mrt_c'] = df['t_air_c']

        # 2. Add default clothing insulation (clo)
        df['clo'] = 0.5  # Default office clothing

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

        df['met'] = df['sensor_id'].apply(get_met_by_space_type)

        # 4. Add system integration fields
        df['room_id'] = df['sensor_id']
        df['zone_id'] = df['sensor_id']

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
        print(df[sample_cols].head())

    else:
        print("❌ No data available for feature engineering")
    return


@app.cell
def _(mo):
    mo.md(r"""### Visual Check of the DataFrame""")
    return


@app.cell
def _(df):
    df.head()
    return


@app.cell
def _(mo):
    mo.md(r"""## 4. Complete Input Data Schema""")
    return


@app.cell
def _(df, pd):
    if len(df) > 0:
        print("=== Schema Validation and Preparation ===")

        # Define required schema for PMV/PPD calculations
        schema_required_fields = [
            'timestamp', 't_air_c', 'rh_pct', 'mrt_c', 'clo', 'met', 'sensor_id'
        ]

        # Check schema completeness
        schema_missing_fields = [field for field in schema_required_fields if field not in df.columns]
        schema_present_fields = [field for field in schema_required_fields if field in df.columns]

        if not schema_missing_fields:
            print("✅ Schema Complete - All required fields present")
        else:
            print(f"⚠️ Missing Fields: {schema_missing_fields}")

        # Display schema summary
        print("\nSchema Summary:")
        print(f"- Total Records: {len(df)}")
        print(f"- Required Fields: {len(schema_required_fields)}")
        print(f"- Present Fields: {len(schema_present_fields)}")
        print(f"- Missing Fields: {len(schema_missing_fields)}")

        # Fix timestamp data type if needed
        if not pd.api.types.is_datetime64_any_dtype(df['timestamp']):
            print("Converting timestamp to datetime format...")
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            print("✅ Timestamp converted to datetime")

        # Validate data types
        print("\nData Type Validation:")

        # Check timestamp
        timestamp_valid = pd.api.types.is_datetime64_any_dtype(df['timestamp'])
        print(f"- timestamp: {'✅ Valid' if timestamp_valid else '⚠️ Not datetime'}")

        # Check numeric fields
        schema_numeric_fields = ['t_air_c', 'rh_pct', 'mrt_c', 'clo', 'met']
        for field in schema_numeric_fields:
            if field in df.columns:
                is_numeric = pd.api.types.is_numeric_dtype(df[field])
                print(f"- {field}: {'✅ Numeric' if is_numeric else '⚠️ Not numeric'}")

        # Show sample of complete schema
        print("\nSample of Complete Schema:")
        schema_cols = [col for col in schema_required_fields if col in df.columns]
        print(df[schema_cols].head())

    else:
        print("❌ No data available for schema validation")
    return


@app.cell
def _(mo):
    mo.md("""## 5. Calculate PMV/PPD Metrics""")
    return


@app.cell
def _(calculate_pmv, calculate_ppd, classify_comfort_band, df, pd):
    if len(df) > 0:
        # Calculate PMV using engineered features from DataFrame
        pmv = calculate_pmv(
            t_air=df['t_air_c'],
            rh=df['rh_pct'],
            air_speed=0.1,  # Default air speed
            mrt=df['mrt_c'],
            clothing=df['clo'],  # Use engineered clo values
            metabolic_rate=df['met']  # Use engineered met values
        )

        # Calculate PPD
        ppd = calculate_ppd(pmv)

        # Classify comfort bands
        comfort_band = classify_comfort_band(pmv)

        # Add results to DataFrame
        df_with_comfort = df.copy()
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
    mo.md(r"""### Visual Check for the Dataframe""")
    return


@app.cell
def _(df_with_comfort):
    df_with_comfort
    return


@app.cell
def _(df_with_comfort):
    # List the unique values in the comfor_bank col of df_with_comfort
    df_with_comfort['comfort_band'].unique().tolist()
    return


@app.cell
def _(df_with_comfort):
    # List all the columns in df_with_comfort
    df_with_comfort.columns.tolist()
    return


@app.cell
def _(mo):
    mo.md("""## 6. Comfort Analysis Results""")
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
    mo.md("""## 7. Space-Level Rollup Analysis""")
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
    mo.md("""## 8. Thermal Comfort Visualizations""")
    return


@app.cell
def _(df_with_comfort, plot_comfort_analysis):
    if len(df_with_comfort) > 0:
        print("Time Series Analysis")

        # Create comfort analysis plot for the first sensor
        first_space = df_with_comfort['sensor_id'].iloc[0] if 'sensor_id' in df_with_comfort.columns else None
        fig_analysis = plot_comfort_analysis(df_with_comfort, first_space)
        print(fig_analysis)
    else:
        print("❌ No visualization data available")
    return (first_space,)


@app.cell
def _(df_with_comfort, first_space, mo, plot_comfort_distribution):
    if len(df_with_comfort) > 0:
        mo.md("### Comfort Distribution Analysis")

        # Create distribution plot
        fig_distribution = plot_comfort_distribution(df_with_comfort, first_space)
        fig_distribution
    else:
        mo.md("❌ **No distribution analysis available**")
    return


@app.cell
def _(df_with_comfort, mo, plot_space_comparison):
    if len(df_with_comfort) > 0 and 'sensor_id' in df_with_comfort.columns:
        mo.md("### Space Comparison Analysis")

        # Create space comparison plot
        fig_comparison = plot_space_comparison(df_with_comfort)
        fig_comparison
    else:
        mo.md("❌ **No space comparison available**")
    return


@app.cell
def _(mo):
    mo.md("""## 9. Export Results for Prototype Report""")
    return


@app.cell
def _(df_with_comfort, mo):
    if len(df_with_comfort) > 0:
        # Prepare data for export according to the defined schema
        export_df = df_with_comfort.copy()

        # Add required fields for the CSV/API schema
        export_df['project_id'] = 'hauska_bim_project'
        export_df['space_id'] = export_df['sensor_id']  # Using sensor_id as space_id for now
        export_df['space_name'] = export_df['sensor_id']  # Using sensor_id as name for now
        export_df['ts_start'] = export_df['timestamp']
        export_df['ts_end'] = export_df['timestamp']  # Same as start for point measurements
        export_df['air_speed_ms'] = 0.1  # Default air speed
        export_df['sample_count'] = 1
        export_df['data_quality_flag'] = 'sufficient'
        export_df['data_path_version'] = 'v1.0'
        export_df['run_id'] = 'thermal_comfort_analysis_001'

        # Select and order columns according to schema
        schema_columns = [
            'project_id', 'space_id', 'space_name', 'ts_start', 'ts_end',
            't_air_c', 'rh_pct', 'air_speed_ms', 'mrt_c', 'clo', 'met',
            'pmv', 'ppd_pct', 'comfort_band', 'sample_count',
            'data_quality_flag', 'data_path_version', 'run_id'
        ]

        export_df = export_df[schema_columns]

        # Export to CSV
        output_path = "../../data/processed/thermal_comfort_results.csv"
        export_df.to_csv(output_path, index=False)

        mo.md(f"✅ **Results exported to:** `{output_path}`")
        mo.md(f"**Records exported:** {len(export_df)}")
        mo.md(f"**Run ID:** thermal_comfort_analysis_001")

        # Show sample of exported data
        export_df.head()
    else:
        mo.md("❌ **No results to export**")
    return


@app.cell
def _(mo):
    mo.md("""## 10. Summary and Next Steps""")
    return


@app.cell
def _(mo):
    mo.md(
        """
    ### Thermal Comfort Analysis Summary

    **Completed:**
    ✅ Data validation and cleaning
    ✅ PMV/PPD calculations using Fanger's equations
    ✅ Comfort band classification (ASHRAE 55)
    ✅ Space-level rollup statistics
    ✅ Comprehensive visualizations
    ✅ Results export for Revit integration

    **Key Results:**
    - Thermal comfort metrics calculated for all data points
    - Space rankings based on comfort performance
    - Data quality validation completed
    - Export schema ready for backend integration

    **Next Steps:**
    1. **Backend Integration:** Implement API endpoints for results persistence
    2. **Revit Integration:** Map comfort parameters to Revit spaces
    3. **Real-time Pipeline:** Integrate with IoT data streams
    4. **Advanced Analytics:** Add trend analysis and predictive capabilities

    **Ready for Phase 3: Handoff Preparation & Backend Integration**
    """
    )
    return


if __name__ == "__main__":
    app.run()
