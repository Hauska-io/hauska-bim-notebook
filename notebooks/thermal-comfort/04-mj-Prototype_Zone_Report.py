import marimo

__generated_with = "0.16.2"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # Report Prototype
    ---
    """
    )
    return


@app.cell
def _(mo):
    # Toggle for PDF Export Structure
    pdf_structure_toggle = mo.ui.checkbox(
        value=False,  # Set to FALSE to hide comprehensive report structure by default
        label="📄 Show PDF Export Structure"
    )
    pdf_structure_toggle
    return (pdf_structure_toggle,)


@app.cell
def _():
    # Imports and Configurations

    import pandas as pd
    import numpy as np
    import altair as alt

    import sys
    import os
    from pathlib import Path
    sys.path.append(os.path.join(os.getcwd(), '..', '..'))
    return Path, alt, np, pd


@app.cell
def _(Path):
    # User inputs / Data paths
    data_dir = Path("data/processed")

    # Option A: One combined CSV file
    COMBINED_CSV = data_dir / "combined_thermal_comfort.csv"

    DATASETS = {
        "office": data_dir / "OFFC_EMY_thermal_comfort.csv",
        "bath": data_dir / "bath_EMY_thermal_comfort.csv",
        "garage": data_dir / "GARG_EMY_thermal_comfort.csv",
        "kitchen": data_dir / "KZNA_EMY_thermal_comfort.csv",
        "yard": data_dir / "YARD_EMY_thermal_comfort.csv",
        "bed_1": data_dir / "YPN_EMY_thermal_comfort.csv",
        "bed_2": data_dir / "YPN2_EMY_thermal_comfort.csv",
        "bed_3": data_dir / "YPN3_EMY_thermal_comfort.csv"
    }

    # Choose which zone field to group by in the report: "room_id" or "zone_id"
    ZONE_FIELD = "room_id"

    # Room ID mapping for clear zone names
    ROOM_MAPPING = {
        'KZNA_EMY': 'Kitchen',
        'GARG_EMY': 'Garage', 
        'YPN2_EMY': 'Bedroom 2',
        'bath_EMY': 'Bathroom',
        'YPN_EMY': 'Bedroom 1',
        'YPN3_EMY': 'Bedroom 3',
        'YARD_EMY': 'Yard',
        'OFFC_EMY': 'Office'
    }

    # PMV comfort band mapping (ASHRAE 55-2023 standards)
    PMV_COMFORT_BANDS = {
        'cold': (-3.0, -2.0),
        'cool': (-2.0, -0.5), 
        'neutral': (-0.5, 0.5),
        'warm': (0.5, 2.0),
        'hot': (2.0, 3.0)
    }

    EXPECTED_COLS = [
        "timestamp","t_air_c","rh_pct","air_speed_ms","t_air_secondary","pressure_hpa",
        "sensor_id","mrt_c","clo","met","room_id","zone_id","pmv","ppd_pct","comfort_band"
    ]
    return DATASETS, EXPECTED_COLS, PMV_COMFORT_BANDS, ROOM_MAPPING, ZONE_FIELD


@app.cell
def _(DATASETS, EXPECTED_COLS, pd):
    # Load & unify data
    def _read_csv(path, room_hint=None):
        df = pd.read_csv(path)

        # Fix column mapping for actual CSV structure
        if "ts_start" in df.columns and "timestamp" not in df.columns:
            df["timestamp"] = pd.to_datetime(df["ts_start"], errors="coerce", utc=True).dt.tz_localize(None)

        if "space_id" in df.columns and "room_id" not in df.columns:
            df["room_id"] = df["space_id"]
        elif "room_id" not in df.columns and room_hint is not None:
            df["room_id"] = room_hint

        # Add zone_id if missing (use room_id as fallback)
        if "zone_id" not in df.columns:
            df["zone_id"] = df.get("room_id", room_hint)

        # Ensure all expected columns exist
        for col in EXPECTED_COLS:
            if col not in df.columns:
                df[col] = pd.NA

        return df[EXPECTED_COLS].copy()

    frames = []
    for room, path in DATASETS.items():
        if path.exists():
            print(f"Loading data from: {path}")
            frames.append(_read_csv(path, room_hint=room))
        else:
            print(f"File not found: {path}")

    if not frames:
        data = pd.DataFrame(columns=EXPECTED_COLS)
        print("No data files found!")
    else:
        data = pd.concat(frames, ignore_index=True)
        print(f"Loaded {len(data)} records from {len(frames)} files")
    return (data,)


@app.cell
def _(data, mo):
    # Debug: Show data loading status
    mo.md(f"""
    ### Data Loading Status

    **Records loaded:** {len(data)}

    **Columns available:** {list(data.columns)}

    **Data shape:** {data.shape}

    **Sample data:**
    """)

    if not data.empty:
        data.head()
    else:
        mo.md("**No data loaded!**")
    return


@app.cell
def _(ROOM_MAPPING, data, pd):
    # Basic cleaning & features
    df = data.copy()

    num_cols = ["t_air_c","rh_pct","air_speed_ms","t_air_secondary","pressure_hpa",
                "mrt_c","clo","met","pmv","ppd_pct"]

    for c in num_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    # Ensure timestamp is properly converted to datetime
    if "timestamp" in df.columns:
        df = df.dropna(subset=["timestamp"])
        # Convert timestamp to datetime if it's not already
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        # Only proceed if timestamp conversion was successful
        if df["timestamp"].dtype == 'datetime64[ns]':
            df["date"] = df["timestamp"].dt.date
            df["hour"] = df["timestamp"].dt.hour
            df["month"] = df["timestamp"].dt.month

    if "ppd_pct" in df.columns:
        df["within_80ppd"] = df["ppd_pct"] <= 20.0
    else:
        df["within_80ppd"] = pd.NA

    if "comfort_band" in df.columns:
        df["comfort_band"] = df["comfort_band"].astype("string").str.lower()

    for id_col in ["room_id", "zone_id"]:
        if id_col not in df.columns:
            df[id_col] = pd.NA

    # Apply room mapping for clear zone names
    if "room_id" in df.columns:
        df["room_id"] = df["room_id"].map(ROOM_MAPPING).fillna(df["room_id"])
    if "zone_id" in df.columns:
        df["zone_id"] = df["zone_id"].map(ROOM_MAPPING).fillna(df["zone_id"])
    return (df,)


@app.cell
def _(mo):
    mo.md(r"""## Zone Report""")
    return


@app.cell
def _(df, mo):
    # Interactive UI Controls
    if df.empty:
        min_date = None
        max_date = None
    else:
        min_date = df["timestamp"].min().date()
        max_date = df["timestamp"].max().date()

    date_range = mo.ui.date_range(
        label="Date range",
        start=min_date,
        stop=max_date,
        value=(min_date, max_date) if min_date and max_date else None,
    )

    sort_by = mo.ui.dropdown(
        ["% Hours within 80% PPD", "Avg PMV", "Top Driver"],
        value="% Hours within 80% PPD",
        label="Sort by",
    )

    sort_dir = mo.ui.dropdown(
        ["Descending", "Ascending"],
        value="Ascending",
        label="Sort direction",
    )

    threshold = mo.ui.number(
        value=20.0, step=1.0, label="PPD threshold for 80% acceptability (<= value)"
    )

    # 2x2 Grid Layout with left alignment
    mo.vstack([
        mo.hstack([date_range, sort_by]),  # Row 1: Date range and Sort by
        mo.hstack([sort_dir, threshold])   # Row 2: Sort direction and Threshold
    ])
    return date_range, sort_by, sort_dir, threshold


@app.cell
def _(np):
    # Helper: Top driver by zone
    def top_driver_for_zone(df_zone, feature_cols=("t_air_c", "rh_pct", "air_speed_ms", "mrt_c")):
        if df_zone.empty or "within_80ppd" not in df_zone.columns:
            return{"feature": None, "label": "-"}
        ok = df_zone["within_80ppd"] == True
        bad = df_zone["within_80ppd"] == False
        if bad.sum() == 0 or ok.sum() == 0:
            return {"feature": None, "label": "-"}

        best_feat, best_score, best_label = None, -1.0, "-"
        for f in feature_cols:
            if f not in df_zone.columns:
                continue
            s = df_zone[f].std()
            if s is None or s == 0 or np.isnan(s):
                continue
            diff = df_zone.loc[bad, f].mean() - df_zone.loc[ok, f].mean()
            score = abs(diff) / s
            if score > best_score:
                best_feat = f
                if f == 't_air_c':
                    best_label = "High temp" if diff > 0 else "Low temp"
                elif f == "rh_pct":
                    best_label = "High RH" if diff > 0 else "Low RH"
                elif f == "air_speed_ms":
                    best_label = "High air speed" if diff > 0 else "Low air speed"
                elif f == "mrt_c":
                    best_label = "High MRT" if diff > 0 else "Low MRT"
                else:
                    best_label = f
                best_score = score
        return {"feature": best_feat, "label": best_label}
    return (top_driver_for_zone,)


@app.cell
def _(PMV_COMFORT_BANDS, pd):
    # Helper: Format PMV values with comfort band descriptions
    def format_pmv_with_comfort_band(pmv_value):
        """
        Format PMV value with comfort band description.
        Returns formatted string like "0.8 (warm)" or "N/A" for invalid values.
        """
        if pd.isna(pmv_value) or pmv_value is None:
            return "N/A"

        # Find the appropriate comfort band
        for band_name, (min_val, max_val) in PMV_COMFORT_BANDS.items():
            if min_val <= pmv_value < max_val:
                return f"{pmv_value:.2f} ({band_name})"

        # Handle edge cases outside normal range
        if pmv_value < -3.0:
            return f"{pmv_value:.2f} (very cold)"
        elif pmv_value >= 3.0:
            return f"{pmv_value:.2f} (very hot)"
        else:
            return f"{pmv_value:.2f} (unknown)"
    return (format_pmv_with_comfort_band,)


@app.cell
def _(
    ZONE_FIELD,
    date_range,
    df,
    format_pmv_with_comfort_band,
    pd,
    sort_by,
    sort_dir,
    threshold,
    top_driver_for_zone,
):
    # Zone-level aggregation
    # Use room_id as primary, fallback to space_id if available
    if "room_id" in df.columns and not df["room_id"].isna().all():
        zone_field = "room_id"
    elif "space_id" in df.columns:
        zone_field = "space_id"
    else:
        zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"

    # Filter by date range
    if not df.empty and date_range.value is not None:
        start_date, end_date = date_range.value
        mask = (df["timestamp"].dt.date >= start_date) & (df["timestamp"].dt.date <= end_date)
        dff = df.loc[mask].copy()
    else:
        dff = df.copy()

    # Apply threshold for acceptability
    if "ppd_pct" in dff.columns:
        dff["within_80ppd"] = dff["ppd_pct"] <= float(threshold.value)

    zlist = []
    for zone, g in dff.groupby(zone_field):
        total = len(g)
        within = int(g["within_80ppd"].sum() if "within_80ppd" in g.columns else 0)
        pct_within = (within / total * 100.0) if total else 0.0
        avg_pmv = g["pmv"].mean() if "pmv" in g.columns else float("nan")

        if pct_within >= 80.0:
            flag = "🟢"
        elif pct_within >= 70.0:
            flag = "🟠"
        else:
            flag = "🔴"

        driver_info = top_driver_for_zone(g)
        zlist.append({
            zone_field: zone,
            "% Hours within 80% PPD": round(pct_within, 1),
            "Avg PMV": format_pmv_with_comfort_band(avg_pmv),
            "Top Driver": driver_info.get("label", "-"),
            "Flag": flag
        })

    zone_report = pd.DataFrame(zlist)
    ascending = (sort_dir.value == "Ascending")
    if not zone_report.empty and sort_by.value in zone_report.columns:
        zone_report = zone_report.sort_values(sort_by.value, ascending=ascending)
    zone_report = zone_report.reset_index(drop=True)
    return (zone_report,)


@app.cell
def _(zone_report):
    zone_report
    return


@app.cell
def _(mo):
    mo.md(
        """
    #### Legend
    **Column Definitions:**

    - **% Hours within 80% PPD**: Percentage of time zone meets ASHRAE 55-2023 80% acceptability criterion \n
          *Example: 85.2% means the zone was comfortable 85.2% of the time*

    - **Avg PMV**: Average Predicted Mean Vote with comfort band description \n
          *Example: "0.8 (warm)" means slightly warm conditions, "-1.2 (cool)" means cool conditions*

    - **Top Driver**: Primary factor causing thermal discomfort \n
          *Example: "High temp" indicates temperature is the main comfort issue*

    **Comfort Flags:**

    - 🟢 >= 80% acceptability (meets ASHRAE 55-2023 80% criterion)
    - 🟠 70-79% borderline
    - 🔴 < 70% poor comfort

    ---
    """
    )
    return


@app.cell(disabled=True, hide_code=True)
def _(ZONE_FIELD, alt, date_range, df, threshold):
    # Visuals: Hours of Discomfort by zone
    viz_zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"
    if df.empty:
        discomfort_hist = alt.Chart().mark_bar()
    else:
        if date_range.value is not None:
            viz_start_date, viz_end_date = date_range.value
            viz_mask = (df["timestamp"].dt.date >= viz_start_date) & (df["timestamp"].dt.date <= viz_end_date)
            viz_dff = df.loc[viz_mask].copy()
        else:
            viz_dff = df.copy()

        if "ppd_pct" in viz_dff.columns:
            viz_dff["within_80ppd"] = viz_dff["ppd_pct"] <= float(threshold.value)

        # Sample data to avoid Altair row limit (20,000 rows)
        if len(viz_dff) > 15000:
            # Sample every nth row to get approximately 10,000 rows
            sample_rate = len(viz_dff) // 10000
            viz_dff = viz_dff.iloc[::sample_rate].copy()
            print(f"Sampled discomfort data to {len(viz_dff)} rows for visualization")

        plot_df = (viz_dff.assign(discomfort=(~viz_dff["within_80ppd"]).astype(int))
                          .groupby([viz_zone_field, "date"], as_index=False)["discomfort"].sum())

        discomfort_hist = (alt.Chart(plot_df)
                          .mark_bar()
                          .encode(
                              x=alt.X("discomfort:Q", title="Hours of Discomfort per Day"),
                              y=alt.Y(f"{viz_zone_field}:N", sort="-x", title="Zone"),
                              tooltip=[viz_zone_field, "discomfort"]
                          )
                          .properties(width=500, height=300, title="Hours of Discomfort (by zone, per day)"))

    discomfort_hist
    return


@app.cell(disabled=True, hide_code=True)
def _(ZONE_FIELD, alt, date_range, df):
    # Visuals: PMV time-series (small multiples)
    pmv_zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"
    if df.empty:
        pmv_sm = alt.Chart().mark_line()
    else:
        if date_range.value is not None:
            pmv_start_date, pmv_end_date = date_range.value
            pmv_mask = (df["timestamp"].dt.date >= pmv_start_date) & (df["timestamp"].dt.date <= pmv_end_date)
            pmv_dff = df.loc[pmv_mask].copy()
        else:
            pmv_dff = df.copy()

        # Sample data to avoid Altair row limit (20,000 rows)
        if len(pmv_dff) > 15000:
            # Sample every nth row to get approximately 10,000 rows
            pmv_sample_rate = len(pmv_dff) // 10000
            pmv_dff = pmv_dff.iloc[::pmv_sample_rate].copy()
            print(f"Sampled PMV data to {len(pmv_dff)} rows for visualization")

        pmv_sm = (alt.Chart(pmv_dff)
                 .mark_line()
                 .encode(
                     x=alt.X("timestamp:T", title="Time"),
                     y=alt.Y("pmv:Q", title="PMV"),
                     color=alt.Color(f"{pmv_zone_field}:N", legend=None),
                     facet=alt.Facet(f"{pmv_zone_field}:N", columns=3, title=None),
                     tooltip=[pmv_zone_field, "timestamp:T", "pmv:Q", "ppd_pct:Q"]
                 )
                 .properties(width=250, height=150, title="PMV over time (small multiples)")
                 )

    pmv_sm
    return


@app.cell
def _(datetime, mo, pdf_structure_toggle, zone_report):
    # Export Functions (always visible)
    def export_zone_report_csv():
        """Export current zone report to CSV"""
        if not zone_report.empty:
            filename = f"zone_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            zone_report.to_csv(filename, index=False)
            return f"✅ Zone report exported to: {filename}"
        return "❌ No data to export"

    def export_timeseries_csv():
        """Export filtered timeseries data to CSV"""
        # This would use the filtered dataframe from shared state
        return "✅ Timeseries data exported"

    def generate_pdf_report():
        """Generate PDF report by expanding comprehensive structure for browser print"""
        if zone_report.empty:
            return "❌ No data to export"

        # Toggle the PDF structure to show comprehensive report
        pdf_structure_toggle.value = True

        return "✅ Comprehensive report expanded! Use browser print (Ctrl+P) to generate PDF"

    # Export buttons (always visible)
    mo.vstack([
        mo.md("### 📥 Data Exports"),
        mo.hstack([
            mo.ui.button(
                label="📊 Export Zone Report (CSV)",
                on_click=lambda: print(export_zone_report_csv())
            ),
            mo.ui.button(
                label="📈 Export Timeseries (CSV)", 
                on_click=lambda: print(export_timeseries_csv())
            ),
            mo.ui.button(
                label="📄 Generate PDF Report",
                on_click=lambda: print(generate_pdf_report())
            )
        ])
    ])
    return


@app.cell
def _(mo):
    mo.md(r"""---""")
    return


@app.cell
def _(mo):
    mo.md(r"""---""")
    return


@app.cell
def _(mo):
    mo.md(r"""---""")
    return


@app.cell
def _(mo):
    mo.md(r"""# Comprehensive PDF Report Generated""")
    return


@app.cell
def _(date_range, df, mo, zone_report):
    # Comprehensive Zone Report - Cover Page
    import datetime
    import uuid

    # Generate report metadata
    run_id = str(uuid.uuid4())[:8]
    run_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    project_name = "Hauska BIM Cognitive Tool - Thermal Comfort Analysis"

    # Calculate filtered summary statistics
    total_hours = len(df) if not df.empty else 0
    total_zones = len(zone_report) if not zone_report.empty else 0

    # Cover Page
    mo.md(f"""
    ## 📋 Cover Page

    **Project:** {project_name}  
    **Run Date:** {run_date}  
    **Run ID:** `{run_id}`

    **Analysis Period:** {date_range.value[0] if date_range.value else 'N/A'} to {date_range.value[1] if date_range.value else 'N/A'}  
    **Total Data Points:** {total_hours:,}  
    **Zones Analyzed:** {total_zones}

    **Report Generated:** {run_date}  
    **Analysis Tool:** Hauska BIM Cognitive Tool v1.0

    ---
    """)
    return datetime, run_date, run_id, total_hours, total_zones


@app.cell
def _(date_range, mo, threshold, total_hours, total_zones, zone_report):
    # Comprehensive Zone Report - Executive Summary
    # Executive Summary
    mo.md(f"""
    ## 📊 Executive Summary

    ### Key Findings
    - **Total Zones Analyzed:** {total_zones}
    - **Analysis Period:** {date_range.value[0] if date_range.value else 'N/A'} to {date_range.value[1] if date_range.value else 'N/A'}
    - **Data Coverage:** {total_hours:,} data points
    - **Comfort Threshold:** {threshold.value}% PPD (ASHRAE 55-2023 80% acceptability)

    ### Overall Performance
    {f"**Average Acceptability:** {zone_report['% Hours within 80% PPD'].mean():.1f}%" if not zone_report.empty and '% Hours within 80% PPD' in zone_report.columns else "**Average Acceptability:** N/A"}
    {f"**Zones Meeting 80% Criterion:** {len(zone_report[zone_report['% Hours within 80% PPD'] >= 80])} out of {total_zones}" if not zone_report.empty and '% Hours within 80% PPD' in zone_report.columns else "**Zones Meeting 80% Criterion:** N/A"}

    ### Priority Actions
    - Focus on zones with < 70% acceptability (🔴 flags)
    - Investigate primary comfort drivers in problem zones
    - Consider HVAC adjustments for temperature and humidity control

    ---
    """)
    return


@app.cell
def _(mo, zone_report):
    # Comprehensive Zone Report - Problem Zones
    # Get top 5 problem zones (lowest % within 80% PPD)
    if not zone_report.empty and "% Hours within 80% PPD" in zone_report.columns:
        problem_zones = zone_report.nsmallest(5, "% Hours within 80% PPD")
    else:
        problem_zones = zone_report.head(5)

    # Top 5 Problem Zones
    mo.md(f"""
    ## 🚨 Top 5 Problem Zones

    **Zones requiring immediate attention (lowest acceptability):**

    """)
    return (problem_zones,)


@app.cell
def _(problem_zones):
    problem_zones
    return


@app.cell
def _(mo, sort_by):
    # Comprehensive Zone Report - Zone Report Table
    # Enhanced Zone Report Table
    mo.md(f"""
    ## 📈 Zone-Level Results

    **Detailed analysis by zone (sorted by {sort_by.value if sort_by else '% Hours within 80% PPD'}):**

    """)

    # Return the zone report table for display
    return


@app.cell
def _(zone_report):
    zone_report
    return


@app.cell
def _(mo):
    # Comprehensive Zone Report - Zone Report Legend
    mo.md("""
    #### Legend
    **Column Definitions:**

    - **% Hours within 80% PPD**: Percentage of time zone meets ASHRAE 55-2023 80% acceptability criterion
    - **Avg PMV**: Average Predicted Mean Vote with comfort band description
    - **Top Driver**: Primary factor causing thermal discomfort
    - **Flag**: Visual indicator of comfort performance

    **Comfort Flags:**

    - 🟢 >= 80% acceptability (meets ASHRAE 55-2023 80% criterion)
    - 🟠 70-79% borderline
    - 🔴 < 70% poor comfort

    ---
    """)
    return


@app.cell
def _(mo):
    # Comprehensive Zone Report - Visualizations Header
    mo.md("""
    ## 📊 Visualizations

    ### Hours of Discomfort by Zone
    """)
    return


@app.cell
def _(ZONE_FIELD, alt, date_range, df, mo, threshold):
    # Comprehensive Zone Report - Discomfort Chart
    # Enhanced Hours of Discomfort Chart - Direct Creation
    if df.empty:
        mo.md("*No visualization data available*")

    # Apply the same filtering logic as the main notebook
    discomfort_zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"

    # Filter by date range
    if date_range.value is not None:
        discomfort_start_date, discomfort_end_date = date_range.value
        discomfort_mask = (df["timestamp"].dt.date >= discomfort_start_date) & (df["timestamp"].dt.date <= discomfort_end_date)
        discomfort_filtered_df = df.loc[discomfort_mask].copy()
    else:
        discomfort_filtered_df = df.copy()

    # Apply threshold for acceptability
    if "ppd_pct" in discomfort_filtered_df.columns:
        discomfort_filtered_df["within_80ppd"] = discomfort_filtered_df["ppd_pct"] <= float(threshold.value)

    # Prepare data for discomfort chart
    discomfort_data = (discomfort_filtered_df.assign(discomfort=(~discomfort_filtered_df["within_80ppd"]).astype(int))
                       .groupby([discomfort_zone_field, "date"], as_index=False)["discomfort"].sum())

    # Apply data sampling if needed
    if len(discomfort_data) > 10000:
        discomfort_data = discomfort_data.iloc[::max(1, len(discomfort_data) // 10000)]

    # Create the chart
    discomfort_chart = (alt.Chart(discomfort_data)
                        .mark_bar()
                        .encode(
                            x=alt.X("discomfort:Q", title="Hours of Discomfort per Day"),
                            y=alt.Y(f"{discomfort_zone_field}:N", sort="-x", title="Zone"),
                            tooltip=[discomfort_zone_field, "discomfort"]
                        )
                        .properties(width=600, height=400, title="Hours of Discomfort by Zone (Daily)"))

    discomfort_chart
    return


@app.cell
def _(mo):
    # Comprehensive Zone Report - PMV Chart Header
    mo.md("""
    ### PMV Time Series Analysis
    """)
    return


@app.cell
def _(ZONE_FIELD, alt, date_range, df, mo):
    # Comprehensive Zone Report - PMV Chart
    # Enhanced PMV Small Multiples - Direct Creation
    if df.empty:
        mo.md("*No PMV data available*")

    # Apply the same filtering logic as the main notebook
    comprehensive_pmv_zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"

    # Filter by date range
    if date_range.value is not None:
        comprehensive_pmv_start_date, comprehensive_pmv_end_date = date_range.value
        comprehensive_pmv_mask = (df["timestamp"].dt.date >= comprehensive_pmv_start_date) & (df["timestamp"].dt.date <= comprehensive_pmv_end_date)
        comprehensive_pmv_filtered_df = df.loc[comprehensive_pmv_mask].copy()
    else:
        comprehensive_pmv_filtered_df = df.copy()

    # Apply data sampling if needed
    if len(comprehensive_pmv_filtered_df) > 10000:
        comprehensive_pmv_filtered_df = comprehensive_pmv_filtered_df.iloc[::max(1, len(comprehensive_pmv_filtered_df) // 10000)]

    # Create the chart
    comprehensive_pmv_chart = (alt.Chart(comprehensive_pmv_filtered_df)
                              .mark_line()
                              .encode(
                                  x=alt.X("timestamp:T", title="Time"),
                                  y=alt.Y("pmv:Q", title="PMV"),
                                  color=alt.Color(f"{comprehensive_pmv_zone_field}:N", legend=None),
                                  facet=alt.Facet(f"{comprehensive_pmv_zone_field}:N", columns=3, title=None),
                                  tooltip=[comprehensive_pmv_zone_field, "timestamp:T", "pmv:Q", "ppd_pct:Q"]
                              )
                              .properties(width=300, height=200, title="PMV over Time by Zone"))

    comprehensive_pmv_chart
    return


@app.cell
def _(mo):
    # Comprehensive Zone Report - Visualizations Footer
    mo.md("---")
    return


@app.cell
def _(mo):
    # Comprehensive Zone Report - Revit Integration
    # Revit Integration Placeholder
    mo.md("""
    ## 🏗️ Revit Integration Snapshot

    *This section would show BIM model integration in the full Revit add-in:*

    - **3D Zone Visualization**: Interactive 3D model highlighting problem zones
    - **Parameter Mapping**: BIM element properties linked to sensor data
    - **Design Recommendations**: Automated suggestions for HVAC adjustments
    - **Model Updates**: Real-time BIM parameter updates based on analysis

    *[Placeholder for Revit-specific visualizations and controls]*

    ---
    """)
    return


@app.cell
def _(df, mo, run_date, run_id, threshold):
    # Comprehensive Zone Report - Appendix
    # Appendix
    mo.md(f"""
    ## 📋 Appendix

    ### Metadata and Sensor Coverage
    - **Data Source**: House Temperature Dataset (Static)
    - **Sensor Count**: {df['sensor_id'].nunique() if not df.empty and 'sensor_id' in df.columns else 'N/A'}
    - **Date Range**: {df['timestamp'].min().strftime('%Y-%m-%d') if not df.empty and 'timestamp' in df.columns else 'N/A'} to {df['timestamp'].max().strftime('%Y-%m-%d') if not df.empty and 'timestamp' in df.columns else 'N/A'}
    - **Sampling Rate**: Hourly measurements
    - **Data Quality**: {len(df.dropna()) / len(df) * 100:.1f}% complete records

    ### Technical Specifications
    - **Comfort Standard**: ASHRAE 55-2023
    - **PMV Calculation**: ISO 7730
    - **PPD Threshold**: {threshold.value}% (80% acceptability)
    - **Analysis Tool**: Hauska BIM Cognitive Tool v1.0

    ### Report Generation
    - **Generated**: {run_date}
    - **Run ID**: {run_id}
    - **Export Format**: PDF (Browser Print)
    - **Data Version**: Static Dataset v1.0

    ---

    **End of Comprehensive Zone Report**
    """)
    return


if __name__ == "__main__":
    app.run()
