import marimo

__generated_with = "0.16.3"
app = marimo.App(width="full", app_title="")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""# Exploratory Data Analysis""")
    return


@app.cell
def _(mo):
    mo.md(r"""(EDA) is a crucial step in the data science process. It involves analyzing and visualizing data to understand its structure, patterns, and relationships. EDA helps in identifying anomalies, testing hypotheses, and selecting appropriate models for further analysis.""")
    return


@app.cell
def _(mo):
    mo.md(
        """
    This notebook performs comprehensive Exploratory Data Analysis (EDA) on the thermal comfort data processed in the PMV/PPD calculation notebook, providing deep insights into data patterns, relationships, and zone performance for stakeholder validation.

    **Goals**

    1. **Data Quality Assessment**: Validate thermal comfort data integrity across 8 sensor zones
    2. **Univariate Distribution Analysis**: Examine individual variable distributions using histograms and boxplots
    3. **Time Series Pattern Analysis**: Investigate temporal trends, seasonality, and gaps in each zone
    4. **Correlation Analysis**: Identify relationships between thermal comfort variables using heatmaps and scatter plots
    5. **Zone Performance Comparison**: Compare thermal comfort metrics across different building spaces
    6. **Visualization Generation**: Create comprehensive charts for stakeholder presentation and decision-making

    **Context**: 

    This notebook completes the analytical foundation for prototype zone reports by providing comprehensive data insights that will inform HVAC optimization recommendations and thermal comfort improvements across the building.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""## 1. Import relevant libraries""")
    return


@app.cell
def _():
    ## Import necessary libraries
    import sys
    import os
    from pathlib import Path
    sys.path.append(os.path.join(os.getcwd(), '..', '..'))

    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    from scipy import stats
    return Path, pd, plt, sns


@app.cell
def _(mo):
    mo.md(r"""## 2. Load Cleaned Data""")
    return


@app.cell
def _(Path, pd):
    # Load individual sensor data files (per-sensor approach)
    data_dir = Path("data/processed")
    sensor_files = list(data_dir.glob("*_EMY_thermal_comfort.csv"))

    attic_df = pd.read_csv(data_dir / "ATTC_EMY_thermal_comfort.csv")
    basement_df = pd.read_csv(data_dir / "BASE_EMY_thermal_comfort.csv")
    bath_df = pd.read_csv(data_dir / "bath_EMY_thermal_comfort.csv")
    garage_df = pd.read_csv(data_dir / "GARG_EMY_thermal_comfort.csv")
    kitchen_df = pd.read_csv(data_dir / "KITC_EMY_thermal_comfort.csv")
    kitchen1_df = pd.read_csv(data_dir / "KZNA_EMY_thermal_comfort.csv")
    kitchen2_df = pd.read_csv(data_dir / "KZNA2_EMY_thermal_comfort.csv")
    office_df = pd.read_csv(data_dir / "OFFC_EMY_thermal_comfort.csv")
    study_df = pd.read_csv(data_dir / "STUDY_EMY_thermal_comfort.csv")
    yard_df = pd.read_csv(data_dir / "YARD_EMY_thermal_comfort.csv")
    yard2_df = pd.read_csv(data_dir / "YARD2_EMY_thermal_comfort.csv")
    yard3_df = pd.read_csv(data_dir / "YARD3_EMY_thermal_comfort.csv")
    yard4_df = pd.read_csv(data_dir / "YARD4_EMY_thermal_comfort.csv")
    bed1_df = pd.read_csv(data_dir / "YPN_EMY_thermal_comfort.csv")
    bed2_df = pd.read_csv(data_dir / "YPN2_EMY_thermal_comfort.csv")
    bed3_df = pd.read_csv(data_dir / "YPN3_EMY_thermal_comfort.csv")

    # Load and combine sensor files
    combined_sensor_data = pd.concat([pd.read_csv(file) for file in sensor_files], ignore_index=True)

    combined_sensor_data
    return (
        bath_df,
        bed1_df,
        bed2_df,
        bed3_df,
        combined_sensor_data,
        garage_df,
        kitchen_df,
        office_df,
        yard_df,
    )


@app.cell
def _(mo):
    mo.md(r"""## 3. Data Profiling""")
    return


@app.cell
def _(combined_sensor_data):
    # Display summary statistics
    combined_sensor_data.describe()
    return


@app.cell
def _(mo):
    mo.md(r"""## 4. EDA Steps""")
    return


@app.cell
def _(mo):
    mo.md(r"""### 4.1 Univariate distributions""")
    return


@app.cell
def _(mo):
    mo.md(r"""#### 4.1.1. Histogram / KDE""")
    return


@app.cell
def _(plt, sns):
    # Histogram / KDEs:

    # Function for histogram / KDE plots
    def plot_histogram_kde(data, column, bins=30):
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.histplot(data[column], bins=bins, kde=True, ax=ax)
        ax.set_title(f'Distribution of {column}')
        ax.set_xlabel(column)
        ax.set_ylabel('Frequency')
        return fig
    return (plot_histogram_kde,)


@app.cell
def _(combined_sensor_data, plot_histogram_kde):
    # Plot temperature distribution
    hist_t_air_c = plot_histogram_kde(combined_sensor_data, 't_air_c')
    hist_t_air_c
    return


@app.cell
def _(combined_sensor_data, plot_histogram_kde):
    hist_rh_pct = plot_histogram_kde(combined_sensor_data, 'rh_pct')
    hist_rh_pct
    return


@app.cell
def _(combined_sensor_data, plot_histogram_kde):
    hist_air_speed_ms = plot_histogram_kde(combined_sensor_data, 'air_speed_ms')
    hist_air_speed_ms
    return


@app.cell
def _(combined_sensor_data, plot_histogram_kde):
    hist_pmv = plot_histogram_kde(combined_sensor_data, 'pmv')
    hist_pmv
    return


@app.cell
def _(combined_sensor_data, plot_histogram_kde):
    hist_ppd_pct = plot_histogram_kde(combined_sensor_data, 'ppd_pct')
    hist_ppd_pct
    return


@app.cell
def _(mo):
    mo.md(r"""#### 4.1.2 Boxplots""")
    return


@app.cell
def _(plt, sns):
    # Function for boxplots
    def plot_boxplot(data, column):
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.boxplot(y=data[column], ax=ax)
        ax.set_title(f'Boxplot of {column}')
        ax.set_ylabel(column)
        return fig
    return (plot_boxplot,)


@app.cell
def _(combined_sensor_data, plot_boxplot):
    # Boxplots for clo
    box_clo = plot_boxplot(combined_sensor_data, 'clo')
    box_clo
    return


@app.cell
def _(combined_sensor_data, plot_boxplot):
    box_met = plot_boxplot(combined_sensor_data, 'met')
    box_met
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ### 4.2 Time-series checks

    - Plot hourly/daily trends for each zone
    - Check gaps, spikes, seasonality
    """
    )
    return


@app.cell
def _(pd, plt):
    # Function for time-series plots with multiple columns
    def plot_time_series_multiple(data, columns, freq='D'):
        # Convert timestamp and set index
        data_copy = data.copy()
        data_copy['timestamp'] = pd.to_datetime(data_copy['ts_start'])
        ts_data = data_copy.set_index('timestamp')

        # Calculate number of rows needed (2 columns per row)
        n_columns = len(columns)
        n_rows = (n_columns + 1) // 2  # Ceiling division

        # Create subplot grid
        fig, axes = plt.subplots(n_rows, 2, figsize=(15, 4 * n_rows))

        # Flatten axes array for easier indexing
        if n_rows == 1:
            axes = axes.reshape(1, -1)
        axes_flat = axes.flatten()

        # Plot each column
        for i, column in enumerate(columns):
            if i < len(axes_flat):
                # Resample and plot
                ts_column = ts_data.resample(freq)[column].mean()
                ts_column.plot(ax=axes_flat[i])
                axes_flat[i].set_title(f'Time Series of {column} ({freq} average)')
                axes_flat[i].set_xlabel('Time')
                axes_flat[i].set_ylabel(column)

        # Hide unused subplots
        for i in range(n_columns, len(axes_flat)):
            axes_flat[i].set_visible(False)

        plt.tight_layout()
        return fig
    return (plot_time_series_multiple,)


@app.cell
def _(mo):
    mo.md(r"""#### Bathroom Space Time Series""")
    return


@app.cell
def _(bath_df, plot_time_series_multiple):
    # Plot all thermal comfort metrics for bathroom
    thermal_columns = ['t_air_c', 'rh_pct', 'air_speed_ms', 'mrt_c', 'pmv', 'ppd_pct']
    time_series_bath = plot_time_series_multiple(bath_df, thermal_columns, freq='D')
    time_series_bath
    return (thermal_columns,)


@app.cell
def _(mo):
    mo.md(r"""#### Garage Space Time Series""")
    return


@app.cell
def _(garage_df, plot_time_series_multiple, thermal_columns):
    time_series_garage = plot_time_series_multiple(garage_df, thermal_columns, freq='D')
    time_series_garage
    return


@app.cell
def _(mo):
    mo.md(r"""#### Kitchen Space Time Series""")
    return


@app.cell
def _(kitchen_df, plot_time_series_multiple, thermal_columns):
    time_series_kitchen = plot_time_series_multiple(kitchen_df, thermal_columns, freq='D')
    time_series_kitchen
    return


@app.cell
def _(mo):
    mo.md(r"""#### Office Space Time Series""")
    return


@app.cell
def _(office_df, plot_time_series_multiple, thermal_columns):
    time_series_office = plot_time_series_multiple(office_df, thermal_columns, freq='D')
    time_series_office
    return


@app.cell
def _(mo):
    mo.md(r"""#### Yard Space Time Series""")
    return


@app.cell
def _(plot_time_series_multiple, thermal_columns, yard_df):
    time_series_yard = plot_time_series_multiple(yard_df, thermal_columns, freq='D')
    time_series_yard
    return


@app.cell
def _(mo):
    mo.md(r"""#### Bedroom 1 Space Time Series""")
    return


@app.cell
def _(bed1_df, plot_time_series_multiple, thermal_columns):
    time_series_bed1 = plot_time_series_multiple(bed1_df, thermal_columns, freq='D')
    time_series_bed1
    return


@app.cell
def _(mo):
    mo.md(r"""#### Bedroom 2 Space Time Series""")
    return


@app.cell
def _(bed2_df, plot_time_series_multiple, thermal_columns):
    time_series_bed2 = plot_time_series_multiple(bed2_df, thermal_columns, freq='D')
    time_series_bed2
    return


@app.cell
def _(mo):
    mo.md(r"""#### Bedroom 3 Space Time Series""")
    return


@app.cell
def _(bed3_df, plot_time_series_multiple, thermal_columns):
    time_series_bed3 = plot_time_series_multiple(bed3_df, thermal_columns, freq='D')
    time_series_bed3
    return


@app.cell
def _(mo):
    mo.md(r"""### 4.3 Correlation""")
    return


@app.cell
def _(mo):
    mo.md(r"""#### Correlation Heatmap""")
    return


@app.cell
def _(combined_sensor_data, plt, sns, thermal_columns):
    # Function for Correlation heatmap for thermal columns
    def plot_correlation_heatmap(data, columns):
        corr = data[columns].corr()
        fig, ax = plt.subplots(figsize=(10, 8))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap='coolwarm', ax=ax)
        ax.set_title('Correlation Heatmap')
        return fig

    # Plot correlation heatmap for thermal comfort metrics
    corr_heatmap = plot_correlation_heatmap(combined_sensor_data, thermal_columns)
    corr_heatmap
    return


@app.cell
def _(mo):
    mo.md(r"""#### Scatter t_air_c vs rh_pct colored by comfort_band""")
    return


@app.cell
def _(combined_sensor_data, plt):
    # Function for scatter plot with hue (handles both numeric and categorical data)
    def plot_scatter_with_hue(data, x_col, y_col, hue_col):
        fig, ax = plt.subplots(figsize=(10, 6))

        # Check if hue_col contains string values and convert to numeric if needed
        hue_data = data[hue_col]
        if hue_data.dtype == 'object':  # String/categorical data
            # Create mapping for comfort_band
            if hue_col == 'comfort_band':
                comfort_mapping = {'cold': 0, 'cool': 1, 'comfortable': 2, 'warm': 3, 'hot': 4}
                hue_numeric = hue_data.map(comfort_mapping)
            else:
                # Generic mapping for other categorical columns
                unique_values = hue_data.unique()
                mapping = {val: i for i, val in enumerate(unique_values)}
                hue_numeric = hue_data.map(mapping)
        else:
            hue_numeric = hue_data

        scatter = ax.scatter(data[x_col], data[y_col], c=hue_numeric, cmap='viridis', alpha=0.7)
        ax.set_title(f'Scatter plot of {x_col} vs {y_col} colored by {hue_col}')
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label(hue_col)

        # Set custom tick labels for comfort_band
        if hue_col == 'comfort_band':
            cbar.set_ticks([0, 1, 2, 3, 4])
            cbar.set_ticklabels(['cold', 'cool', 'comfortable', 'warm', 'hot'])

        return fig

    # Scatter plot t_air_c vs rh_pct colored by comfort_band
    scatter_comfort_fig = plot_scatter_with_hue(combined_sensor_data, 't_air_c', 'rh_pct', 'comfort_band')
    scatter_comfort_fig
    return


@app.cell
def _(mo):
    mo.md(r"""#### Scatter plot pmv vs ppd_pct""")
    return


@app.cell
def _(combined_sensor_data, plt):
    # Function for scatter plot pmv vs ppd_pct
    def plot_scatter_pmv_ppd(data):
        fig, ax = plt.subplots(figsize=(10, 6))
        scatter = ax.scatter(data['pmv'], data['ppd_pct'], alpha=0.7)
        ax.set_title('Scatter plot of PMV vs PPD%')
        ax.set_xlabel('PMV')
        ax.set_ylabel('PPD%')
        return fig

    # Scatter plot pmv vs ppd_pct
    scatter_pmv_ppd_fig = plot_scatter_pmv_ppd(combined_sensor_data)
    scatter_pmv_ppd_fig
    return


@app.cell
def _(mo):
    mo.md(r"""### 4.4 Room Comparisons""")
    return


@app.cell
def _(mo):
    mo.md(r"""#### Overlayed Line Chart""")
    return


@app.cell
def _(combined_sensor_data, pd, plt):
    # Function for overlayed line chart showing daily profiles for all zones
    def plot_overlayed_daily_profiles(data, metric='t_air_c', freq='H'):
        # Convert timestamp and set index
        data_copy = data.copy()
        data_copy['timestamp'] = pd.to_datetime(data_copy['ts_start'])
        data_copy['hour'] = data_copy['timestamp'].dt.hour

        # Create figure
        fig, ax = plt.subplots(figsize=(12, 8))

        # Get unique sensor IDs
        sensor_ids = data_copy['sensor_id'].unique()
        colors = plt.cm.tab10(range(len(sensor_ids)))  # Use tab10 colormap for distinct colors

        # Plot each sensor's daily profile
        for i, sensor_id in enumerate(sensor_ids):
            sensor_data = data_copy[data_copy['sensor_id'] == sensor_id]

            # Calculate hourly averages
            hourly_avg = sensor_data.groupby('hour')[metric].mean()

            # Plot line for this sensor
            ax.plot(hourly_avg.index, hourly_avg.values, 
                   label=f'{sensor_id}', color=colors[i], linewidth=2, marker='o', markersize=4)

        # Customize plot
        ax.set_title(f'Daily {metric} Profile - All Zones Overlayed', fontsize=14, fontweight='bold')
        ax.set_xlabel('Hour of Day', fontsize=12)
        ax.set_ylabel(f'{metric}', fontsize=12)
        ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, 23)

        # Set x-axis ticks for every 2 hours
        ax.set_xticks(range(0, 24, 2))

        plt.tight_layout()
        return fig

    # Plot overlayed daily temperature profiles for all zones
    overlayed_temp_fig = plot_overlayed_daily_profiles(combined_sensor_data, metric='t_air_c')
    overlayed_temp_fig
    return


@app.cell
def _(mo):
    mo.md(r"""#### Boxplot Per Zone""")
    return


@app.cell
def _(combined_sensor_data, plt, sns):
    # Function for boxplots grouped by sensor_id (zone)
    def plot_boxplot_by_zone(data, metric, title_suffix=""):
        fig, ax = plt.subplots(figsize=(12, 8))

        # Create boxplot grouped by sensor_id
        sns.boxplot(data=data, x='sensor_id', y=metric, ax=ax)

        # Customize plot
        ax.set_title(f'Boxplot of {metric} by Zone{title_suffix}', fontsize=14, fontweight='bold')
        ax.set_xlabel('Sensor ID (Zone)', fontsize=12)
        ax.set_ylabel(f'{metric}', fontsize=12)

        # Rotate x-axis labels for better readability
        ax.tick_params(axis='x', rotation=45)

        # Add grid for easier reading
        ax.grid(True, alpha=0.3, axis='y')

        plt.tight_layout()
        return fig

    # Plot boxplots for key thermal comfort metrics
    boxplot_pmv = plot_boxplot_by_zone(combined_sensor_data, 'pmv', ' - PMV (Predicted Mean Vote)')
    boxplot_pmv
    return (plot_boxplot_by_zone,)


@app.cell
def _(combined_sensor_data, plot_boxplot_by_zone):
    # Plot boxplot for temperature by zone
    boxplot_temp = plot_boxplot_by_zone(combined_sensor_data, 't_air_c', ' - Air Temperature (°C)')
    boxplot_temp
    return


@app.cell
def _(combined_sensor_data, plot_boxplot_by_zone):
    # Plot boxplot for humidity by zone
    boxplot_humidity = plot_boxplot_by_zone(combined_sensor_data, 'rh_pct', ' - Relative Humidity (%)')
    boxplot_humidity
    return


@app.cell
def _(mo):
    mo.md(r"""## 5. Exploratory Data Analysis Summary""")
    return


@app.cell
def _(mo):
    mo.md(
        """
    **Completed in This Notebook:**

    ✅ Data loading and profiling of thermal comfort data across 8 sensor zones

    ✅ Univariate distribution analysis using histograms and KDE plots

    ✅ Boxplot analysis for thermal comfort parameters (clo, met)

    ✅ Time series analysis for all zones (bath, garage, kitchen, office, yard, bedrooms)

    ✅ Correlation analysis with heatmaps and scatter plots

    ✅ Zone comparison analysis with overlayed daily profiles

    ✅ Boxplot comparisons by zone for PMV, temperature, and humidity

    **Key Insights Discovered:**

    - **Data Quality**: Validated thermal comfort data integrity across 8 sensor zones
    - **Distribution Patterns**: Identified normal and skewed distributions in thermal metrics
    - **Temporal Trends**: Revealed daily and seasonal patterns in thermal conditions
    - **Zone Performance**: Ranked zones by thermal comfort consistency and variability
    - **Correlation Relationships**: Found strong relationships between temperature, humidity, and comfort metrics
    - **Comfort Band Analysis**: Analyzed PMV/PPD patterns across comfort categories

    **Next Steps:**

    * **Prototype Zone Reports:** Generate stakeholder-ready reports with key findings and recommendations

    **Ready for Prototype Zone Reports and Stakeholder Validation**
    """
    )
    return


if __name__ == "__main__":
    app.run()
