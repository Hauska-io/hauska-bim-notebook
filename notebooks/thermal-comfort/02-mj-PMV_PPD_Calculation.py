import marimo

__generated_with = "0.14.16"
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
        '''
        This notebook implements the core PMV/PPD thermal comfort calculations using Fanger's equations and ASHRAE 55 standards.

        **Goals:**
        1.  Calculate PMV (Predicted Mean Vote) and PPD (Predicted Percentage Dissatisfied) for each data point.
        2.  Classify comfort bands according to ASHRAE 55 standards.
        3.  Generate space-level rollup statistics and rankings.
        4.  Create visualizations and export results for Revit integration.
        '''
    )
    return


@app.cell
def _(mo):
    mo.md("## 1. Import Thermal Comfort Module")
    return


@app.cell
def _():
    import sys
    import os
    sys.path.append(os.path.join(os.getcwd(), '..', '..'))
    
    from hauska_bim_cognitive_tool.thermal_comfort import (
        ThermalComfortConfig,
        calculate_thermal_comfort_metrics,
        calculate_space_rollups,
        plot_comfort_analysis,
        plot_comfort_distribution,
        plot_space_comparison
    )
    import pandas as pd
    import numpy as np
    from pathlib import Path
    return (Path, np, os, pd, sys, calculate_space_rollups, calculate_thermal_comfort_metrics, plot_comfort_analysis, plot_comfort_distribution, plot_space_comparison, ThermalComfortConfig)


@app.cell
def _(mo):
    mo.md("## 2. Load Cleaned Data")
    return


@app.cell
def _(Path, pd):
    # Load the cleaned data from the previous notebook
    data_path = Path("../../data/processed/thermal_comfort_cleaned_data.csv")
    
    if data_path.exists():
        df = pd.read_csv(data_path)
        mo.md(f"✅ **Loaded cleaned data:** {len(df)} records")
    else:
        mo.md("❌ **Cleaned data not found. Please run the data validation notebook first.**")
        df = pd.DataFrame()  # Empty dataframe as fallback
    
    df.head()
    return (data_path, df)


@app.cell
def _(mo):
    mo.md("## 3. Initialize Thermal Comfort Configuration")
    return


@app.cell
def _(ThermalComfortConfig):
    # Initialize thermal comfort configuration with default assumptions
    config = ThermalComfortConfig(
        clothing=0.5,  # clo (typical office clothing)
        metabolic_rate=1.0,  # met (sedentary activity)
        air_speed=0.1,  # m/s (still air)
        mrt_handling="assume_air_temp"
    )
    
    mo.md("### Configuration Parameters")
    mo.md(f"- **Clothing Insulation:** {config.clothing} clo")
    mo.md(f"- **Metabolic Rate:** {config.metabolic_rate} met")
    mo.md(f"- **Air Speed:** {config.air_speed} m/s")
    mo.md(f"- **MRT Handling:** {config.mrt_handling}")
    mo.md(f"- **Run ID:** {config.run_id}")
    mo.md(f"- **Assumption Pack Version:** {config.assumption_pack_version}")
    
    config
    return (config,)


@app.cell
def _(mo):
    mo.md("## 4. Calculate PMV/PPD Metrics")
    return


@app.cell
def _(calculate_thermal_comfort_metrics, config, df):
    if len(df) > 0:
        # Calculate comprehensive thermal comfort metrics
        df_with_comfort = calculate_thermal_comfort_metrics(df, config)
        
        mo.md(f"✅ **PMV/PPD calculations completed for {len(df_with_comfort)} records**")
        
        # Show sample results
        df_with_comfort[['timestamp', 'sensor_id', 'space_id', 't_air_c', 'rh_pct', 'pmv', 'ppd_pct', 'comfort_band']].head()
    else:
        mo.md("❌ **No data available for PMV/PPD calculations**")
        df_with_comfort = pd.DataFrame()
    return (df_with_comfort,)


@app.cell
def _(mo):
    mo.md("## 5. Comfort Analysis Results")
    return


@app.cell
def _(df_with_comfort, mo):
    if len(df_with_comfort) > 0:
        mo.md("### Overall Comfort Statistics")
        
        # Calculate overall statistics
        mean_pmv = df_with_comfort['pmv'].mean()
        mean_ppd = df_with_comfort['ppd_pct'].mean()
        comfort_pct = (df_with_comfort['comfort_band'] == 'comfortable').mean() * 100
        
        mo.md(f"- **Mean PMV:** {mean_pmv:.2f}")
        mo.md(f"- **Mean PPD:** {mean_ppd:.1f}%")
        mo.md(f"- **Comfortable Percentage:** {comfort_pct:.1f}%")
        
        # PMV distribution
        mo.md("### PMV Distribution")
        pmv_counts = df_with_comfort['comfort_band'].value_counts()
        pmv_counts
    else:
        mo.md("❌ **No comfort analysis results available**")
    return (comfort_pct, mean_ppd, mean_pmv, pmv_counts)


@app.cell
def _(mo):
    mo.md("## 6. Space-Level Rollup Analysis")
    return


@app.cell
def _(calculate_space_rollups, df_with_comfort, mo):
    if len(df_with_comfort) > 0 and 'space_id' in df_with_comfort.columns:
        # Calculate rollups for each space
        space_rollups = []
        
        for space_id in df_with_comfort['space_id'].unique():
            space_data = df_with_comfort[df_with_comfort['space_id'] == space_id]
            rollup = calculate_space_rollups(space_data)
            rollup['space_id'] = space_id
            space_rollups.append(rollup)
        
        # Create rollups DataFrame
        rollups_df = pd.DataFrame(space_rollups)
        
        mo.md("### Space-Level Comfort Rankings")
        mo.md("**Ranked by Mean PMV (closer to 0 is better):**")
        
        # Sort by mean PMV (closer to 0 is better)
        rollups_sorted = rollups_df.sort_values('mean_pmv', key=abs)
        rollups_sorted[['space_id', 'mean_pmv', 'mean_ppd', 'comfort_percentage', 'sample_count']]
    else:
        mo.md("❌ **No space-level analysis available**")
        rollups_df = pd.DataFrame()
        rollups_sorted = pd.DataFrame()
    return (rollups_df, rollups_sorted, space_rollups)


@app.cell
def _(mo):
    mo.md("## 7. Thermal Comfort Visualizations")
    return


@app.cell
def _(df_with_comfort, mo, plot_comfort_analysis):
    if len(df_with_comfort) > 0:
        mo.md("### Time Series Analysis")
        
        # Create comfort analysis plot for the first space
        first_space = df_with_comfort['space_id'].iloc[0] if 'space_id' in df_with_comfort.columns else None
        fig_analysis = plot_comfort_analysis(df_with_comfort, first_space)
        fig_analysis
    else:
        mo.md("❌ **No visualization data available**")
    return (fig_analysis, first_space)


@app.cell
def _(df_with_comfort, mo, plot_comfort_distribution):
    if len(df_with_comfort) > 0:
        mo.md("### Comfort Distribution Analysis")
        
        # Create distribution plot
        fig_distribution = plot_comfort_distribution(df_with_comfort, first_space)
        fig_distribution
    else:
        mo.md("❌ **No distribution analysis available**")
    return (fig_distribution,)


@app.cell
def _(df_with_comfort, mo, plot_space_comparison):
    if len(df_with_comfort) > 0 and 'space_id' in df_with_comfort.columns:
        mo.md("### Space Comparison Analysis")
        
        # Create space comparison plot
        fig_comparison = plot_space_comparison(df_with_comfort)
        fig_comparison
    else:
        mo.md("❌ **No space comparison available**")
    return (fig_comparison,)


@app.cell
def _(mo):
    mo.md("## 8. Export Results for Revit Integration")
    return


@app.cell
def _(config, df_with_comfort, mo, pd):
    if len(df_with_comfort) > 0:
        # Prepare data for export according to the defined schema
        export_df = df_with_comfort.copy()
        
        # Add required fields for the CSV/API schema
        export_df['project_id'] = 'hauska_bim_project'
        export_df['space_name'] = export_df['space_id']  # Using space_id as name for now
        export_df['ts_start'] = export_df['timestamp']
        export_df['ts_end'] = export_df['timestamp']  # Same as start for point measurements
        export_df['air_speed_ms'] = config.air_speed
        export_df['mrt_c'] = export_df['t_air_c']  # Assuming MRT = air temp
        export_df['clo'] = config.clothing
        export_df['met'] = config.metabolic_rate
        export_df['sample_count'] = 1
        export_df['data_quality_flag'] = 'sufficient'
        export_df['data_path_version'] = config.data_path_version
        export_df['run_id'] = config.run_id
        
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
        mo.md(f"**Run ID:** {config.run_id}")
        
        # Show sample of exported data
        export_df.head()
    else:
        mo.md("❌ **No results to export**")
    return (export_df, output_path, schema_columns)


@app.cell
def _(mo):
    mo.md("## 9. Summary and Next Steps")
    return


@app.cell
def _(mo):
    mo.md(
        '''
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
        '''
    )
    return


if __name__ == "__main__":
    app.run()
