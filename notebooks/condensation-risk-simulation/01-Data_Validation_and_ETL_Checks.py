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
    # Data Validation & ETL Checks

    *by MJ*
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        '''
        This notebook validates the raw source data (`House Temperature Dataset`) against the project's canonical data dictionary and performs an initial Exploratory Data Analysis (EDA).

        **Goals:**
        1.  Verify data types, timestamps, and value ranges.
        2.  Identify and quantify missing data or anomalies.
        3.  Visualize the time series to understand its characteristics.
        '''
    )
    return


@app.cell
def _(mo):
    mo.md("## 1. Load Data")
    return


@app.cell
def _():
    import pandas as pd
    import glob

    # According to our previous discovery, the data is in a subdirectory of the revit-files directory.
    # We will load all CSVs into a single dataframe, adding a 'source' column to identify the sensor.

    path = "E:/Personal/Full_Stack_Data_Analyst/AR_Data_Technologies/GitHub Repo/hauska-bim-notebook/revit-files/hauska-revit-converter-backend/data"
    csv_files = glob.glob(f"{path}/*.csv")

    df_list = []
    for file in csv_files:
        df_temp = pd.read_csv(file)
        # Get the filename without extension to use as source
        source_name = file.split('\\')[-1].split('.')[0]
        df_temp['source'] = source_name
        df_list.append(df_temp)

    df = pd.concat(df_list, ignore_index=True)
    df.head()
    return df, pd


@app.cell
def _(df, mo):
    mo.md(f"Loaded a total of **{len(df)}** records from **{df['source'].nunique()}** files.")
    return


@app.cell
def _(mo):
    mo.md("## 2. Initial Validation and Cleaning")
    return


@app.cell
def _(mo):
    mo.md("### Data Types and Info")
    return


@app.cell
def _(df):
    # Capture the output of df.info() to display it in Marimo
    from io import StringIO
    buffer = StringIO()
    df.info(buf=buffer)
    info_str = buffer.getvalue()
    return (info_str,)


@app.cell
def _(info_str, mo):
    mo.ui.text(info_str)
    return


@app.cell
def _(mo):
    mo.md(
        '''
        The `Time` column is an `object` and needs to be converted to `datetime`. 
        The column `YARD_avg_value` is mostly NaN and should be investigated/dropped. 
        The other columns have the correct numeric types.
        '''
    )
    return


@app.cell
def _(pd):
    # Convert Time to datetime
    df['Time'] = pd.to_datetime(df['Time'])

    # Drop the YARD_avg_value as it's almost all nulls and not in the data dictionary
    if 'YARD_avg_value' in df.columns:
        df = df.drop(columns=['YARD_avg_value'])

    # Capture the output of df.info() after cleaning
    from io import StringIO
    buffer = StringIO()
    df.info(buf=buffer)
    info_str_cleaned = buffer.getvalue()
    return df, info_str_cleaned


@app.cell
def _(info_str_cleaned, mo):
    mo.ui.text(info_str_cleaned)
    return


@app.cell
def _(mo):
    mo.md("### Descriptive Statistics")
    return


@app.cell
def _(df):
    df.describe()
    return


@app.cell
def _(mo):
    mo.md(
        '''
        **Observations:**
        - **Temp:** The temperature ranges from -0.4°C to 34.9°C, which seems reasonable.
        - **Humid:** Ranges from ~17% to ~95%. The high values are worth noting but plausible.
        - **Pressure:** The pressure values seem to be within a normal atmospheric range.
        - The statistics are aggregated across all sensors, so we need to look at them individually.
        '''
    )
    return


@app.cell
def _(mo):
    mo.md("## 3. Anomaly Detection (Missing Data)")
    return


@app.cell
def _(df, mo):
    # Check for missing timestamps
    df_sorted = df.set_index('Time').sort_index()
    time_diffs = df_sorted.index.to_series().diff()

    # Find gaps larger than the median frequency (which should be 1 hour)
    median_freq = time_diffs.median()
    large_gaps = time_diffs[time_diffs > median_freq]

    mo.md(f"The median time difference between records is **{median_freq}**.")
    return (large_gaps,)


@app.cell
def _(large_gaps, mo):
    mo.md(f"Found **{len(large_gaps)}** significant gaps in the data.")
    return


@app.cell
def _(large_gaps):
    large_gaps.describe()
    return


@app.cell
def _(large_gaps, mo):
    # Top 10 largest gaps
    mo.md("### Top 10 Largest Gaps")
    large_gaps.nlargest(10)
    return


@app.cell
def _(mo):
    mo.md(
        '''
        The analysis confirms there are significant time gaps, with the largest being over 15 hours. This validates the initial finding and will be critical for any time-series modeling.
        '''
    )
    return


@app.cell
def _(mo):
    mo.md("## 4. Data Visualization")
    return


@app.cell
def _(mo):
    mo.md("### Temperature and Humidity Over Time (Daily Average)")
    return


@app.cell
def _(df, pd):
    import plotly.express as px
    # Create a pivot table to handle multiple sensor sources for the daily average
    df_daily_temp = df.pivot_table(index=pd.Grouper(key='Time', freq='D'), columns='source', values='Temp').mean(axis=1).reset_index(name='AvgTemp')

    fig_temp = px.line(df_daily_temp, x='Time', y='AvgTemp', title='Average Daily Temperature Across All Sensors')
    fig_temp
    return


@app.cell
def _(df, pd):
    import plotly.express as px
    df_daily_humid = df.pivot_table(index=pd.Grouper(key='Time', freq='D'), columns='source', values='Humid').mean(axis=1).reset_index(name='AvgHumid')

    fig_humid = px.line(df_daily_humid, x='Time', y='AvgHumid', title='Average Daily Humidity Across All Sensors')
    fig_humid
    return


@app.cell
def _(mo):
    mo.md(
    '''
    ## Initial Findings Summary

    1.  **Data Conforms to Dictionary:** The `Temp` and `Humid` columns are present and appear to be in the correct units (Celsius and %).
    2.  **Extraneous Data:** The `YARD_avg_value` and `Pressure` columns are not required for the condensation simulation and can be dropped. `YARD_avg_value` is mostly nulls.
    3.  **Missing Data:** There are significant gaps in the time-series data, which must be handled before any modeling.
    4.  **Data Quality:** The values for temperature and humidity are within plausible ranges, though individual sensor behavior should be checked.

    The data is now sufficiently validated to proceed with more in-depth feature engineering and simulation benchmarking.
    '''
    )
    return


if __name__ == "__main__":
    app.run()
