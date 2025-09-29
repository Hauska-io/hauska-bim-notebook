# Zone Report (Thermal Comfort) — Marimo Notebook
# ------------------------------------------------
# This notebook builds the Example Zone Report directly from time-series
# with columns:
# ["timestamp","t_air_c","rh_pct","air_speed_ms","t_air_secondary","pressure_hpa",
#  "sensor_id","mrt_c","clo","met","room_id","zone_id","pmv","ppd_pct","comfort_band"]
#
# How to run:
#   1) pip install "marimo[recommended]" pandas numpy altair
#   2) marimo edit / marimo run this file
#
# Notes:
# - No ML required; this is descriptive analytics tied to the Zone Report.
# - Assumes PPD ≤ 20% => within 80% acceptability (ASHRAE 55).
# - You can point to multiple CSV files (one per zone) or one combined CSV.

import marimo  # type: ignore

__generated_with = "0.16.0"
app = marimo.App()

# ---------------
# Imports & Config
# ---------------
@app.cell
def _():
    import pandas as pd
    import numpy as np
    import altair as alt
    from pathlib import Path
    return alt, np, pd, Path


# -----------------------
# User inputs / Data paths
# -----------------------
@app.cell
def _(pd):
    # === Option A: One combined CSV ===
    # Set this to a single CSV that already contains all rooms/zones (recommended).
    COMBINED_CSV = ""  # e.g., "data/all_zones.csv"

    # === Option B: Multiple CSVs (one per dataset / room) ===
    # Provide a dict: {"office": "path/to/office.csv", "bedroom1": "...", ...}
    DATASETS = {
        # "office": "data/office.csv",
        # "bedroom1": "data/bedroom1.csv",
        # "bedroom2": "data/bedroom2.csv",
        # "bedroom3": "data/bedroom3.csv",
        # "garage": "data/garage.csv",
        # "yard": "data/yard.csv",
        # "kitchen": "data/kitchen.csv",
        # "bathroom": "data/bathroom.csv",
    }

    # Choose which zone field to group by in the report: "room_id" or "zone_id".
    ZONE_FIELD = "room_id"

    # Columns expected
    EXPECTED_COLS = [
        "timestamp","t_air_c","rh_pct","air_speed_ms","t_air_secondary","pressure_hpa",
        "sensor_id","mrt_c","clo","met","room_id","zone_id","pmv","ppd_pct","comfort_band"
    ]

    return COMBINED_CSV, DATASETS, EXPECTED_COLS, ZONE_FIELD


# -----------------
# Load & unify data
# -----------------
@app.cell
def _(COMBINED_CSV, DATASETS, EXPECTED_COLS, pd):
    def _read_csv(path, room_hint=None):
        df = pd.read_csv(path)
        if "timestamp" in df.columns:
            df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True).dt.tz_localize(None)
        # If room_id missing, fill from filename hint
        if "room_id" not in df.columns and room_hint is not None:
            df["room_id"] = room_hint
        # Ensure all expected columns exist
        for col in EXPECTED_COLS:
            if col not in df.columns:
                df[col] = pd.NA
        return df[EXPECTED_COLS].copy()

    frames = []
    if COMBINED_CSV:
        frames.append(_read_csv(COMBINED_CSV))
    else:
        for room, path in DATASETS.items():
            frames.append(_read_csv(path, room_hint=room))

    if not frames:
        # Create an empty frame with expected columns to avoid downstream errors.
        data = pd.DataFrame(columns=EXPECTED_COLS)
    else:
        data = pd.concat(frames, ignore_index=True)

    return data


# -------------------------
# Basic cleaning & features
# -------------------------
@app.cell
def _(data, np, pd):
    df = data.copy()

    # Coerce numeric types where possible
    num_cols = ["t_air_c","rh_pct","air_speed_ms","t_air_secondary","pressure_hpa",
                "mrt_c","clo","met","pmv","ppd_pct"]
    for c in num_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    # Drop rows without timestamp
    if "timestamp" in df.columns:
        df = df.dropna(subset=["timestamp"])

    # Time features
    if "timestamp" in df.columns:
        df["date"] = df["timestamp"].dt.date
        df["hour"] = df["timestamp"].dt.hour
        df["month"] = df["timestamp"].dt.month

    # Comfort acceptability (ASHRAE 80% band proxy): PPD ≤ 20
    if "ppd_pct" in df.columns:
        df["within_80ppd"] = df["ppd_pct"] <= 20.0
    else:
        df["within_80ppd"] = pd.NA

    # Normalize comfort_band text (optional)
    if "comfort_band" in df.columns:
        df["comfort_band"] = df["comfort_band"].astype("string").str.lower()

    # Ensure identifiers exist
    for id_col in ["room_id","zone_id"]:
        if id_col not in df.columns:
            df[id_col] = pd.NA

    return df


# --------------------------
# Helper: Top driver by zone
# --------------------------
@app.cell
def _():
    # Top driver: compare feature means between discomfort vs comfort hours.
    # Return both the feature and a human label describing direction.
    def top_driver_for_zone(df_zone, feature_cols=("t_air_c","rh_pct","air_speed_ms","mrt_c")):
        if df_zone.empty or "within_80ppd" not in df_zone.columns:
            return {"feature": None, "label": "—"}

        ok = df_zone["within_80ppd"] == True
        bad = df_zone["within_80ppd"] == False
        if bad.sum() == 0 or ok.sum() == 0:
            return {"feature": None, "label": "—"}

        best_feat, best_score, best_label = None, -1.0, "—"
        for f in feature_cols:
            if f not in df_zone.columns:
                continue
            s = df_zone[f].std()
            if s is None or s == 0 or np.isnan(s):
                continue
            diff = df_zone.loc[bad, f].mean() - df_zone.loc[ok, f].mean()
            score = abs(diff) / s  # standardized effect size
            if score > best_score:
                best_feat = f
                # Directional label
                if f == "t_air_c":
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

    import numpy as np
    return np, top_driver_for_zone


# ---------------------
# Zone-level aggregation
# ---------------------
@app.cell
def _(df, pd, top_driver_for_zone, ZONE_FIELD):
    zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"
    zlist = []
    for zone, g in df.groupby(zone_field):
        total = len(g)
        within = int(g["within_80ppd"].sum()) if "within_80ppd" in g.columns else 0
        pct_within = (within / total * 100.0) if total else 0.0
        avg_pmv = g["pmv"].mean() if "pmv" in g.columns else float("nan")

        # Flag thresholds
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
            "Avg PMV": None if pd.isna(avg_pmv) else round(avg_pmv, 2),
            "Top Driver": driver_info.get("label", "—"),
            "Flag": flag,
        })

    zone_report = pd.DataFrame(zlist).sort_values("% Hours within 80% PPD", ascending=False).reset_index(drop=True)
    return zone_field, zone_report


# ---------------------
# Display: Zone Report
# ---------------------
@app.cell
def _(zone_field, zone_report):
    title = f"Zone Report (grouped by {zone_field})"
    title, zone_report


# -------------------------------
# Visuals: Hours of Discomfort by zone
# -------------------------------
@app.cell
def _(alt, df, ZONE_FIELD):
    zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"
    if df.empty:
        discomfort_hist = alt.Chart().mark_bar()
    else:
        plot_df = (df.assign(discomfort=(~df["within_80ppd"]).astype(int))
                     .groupby([zone_field, "date"], as_index=False)["discomfort"].sum())
        discomfort_hist = (alt.Chart(plot_df)
            .mark_bar()
            .encode(
                x=alt.X("discomfort:Q", title="Hours of Discomfort per Day"),
                y=alt.Y(f"{zone_field}:N", sort="-x", title="Zone"),
                tooltip=[zone_field, "discomfort"]
            )
            .properties(width=500, height=300, title="Hours of Discomfort (by zone, per day)")
        )
    discomfort_hist


# --------------------------------------
# Visuals: PMV time-series (small multiples)
# --------------------------------------
@app.cell
def _(alt, df, ZONE_FIELD):
    zone_field = ZONE_FIELD if ZONE_FIELD in df.columns else "room_id"
    if df.empty:
        pmv_sm = alt.Chart().mark_line()
    else:
        pmv_sm = (alt.Chart(df)
            .mark_line()
            .encode(
                x=alt.X("timestamp:T", title="Time"),
                y=alt.Y("pmv:Q", title="PMV"),
                color=alt.Color(f"{zone_field}:N", legend=None),
                facet=alt.Facet(f"{zone_field}:N", columns=3, title=None),
                tooltip=[zone_field, "timestamp:T", "pmv:Q", "ppd_pct:Q"]
            )
            .properties(width=250, height=150, title="PMV over time (small multiples)")
        )
    pmv_sm


# ---------------------
# Export: CSV artifact
# ---------------------
@app.cell
def _(Path, zone_report):
    out_path = Path("zone_report.csv")
    try:
        zone_report.to_csv(out_path, index=False)
        saved = True
    except Exception:
        saved = False
    msg = f"Saved: {out_path.resolve()}" if saved else "Could not save report (check permissions)."
    msg
    

if __name__ == "__main__":
    app.run()
