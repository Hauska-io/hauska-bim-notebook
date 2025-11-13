import marimo

__generated_with = "0.17.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""# 03 - Initial Dataset Exploration""")
    return


@app.cell
def _():
    # Import relevant libraries
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    import os
    import sys
    import warnings
    warnings.filterwarnings("ignore")
    pd.set_option("display.max_columns", None)

    # Get current working directory
    current_dir = os.getcwd()
    print(current_dir)
    return current_dir, os, pd


@app.cell
def _(mo):
    mo.md(r"""## Data Dictionary""")
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Metadata Dictionary

    [Source](https://github.com/buds-lab/building-data-genome-project-2/wiki/Building-data-collection)

    The collection of the metadata and whole building meter data from the various sites outlined in Table 1 from the attached paper was done by the author team of this paper from September 2017 until May of 2019. Seven of the sites from this list are online data sources that were found online and are freely downloadable without the use of login credentials. These sites are considered open access data sources and are publicly available. Table from that paper outlines these seven sites and the online link to the main downloading interface for the data. The remaining twelve sites did not have online, publicly available data feeds and therefore there were facilities management professionals involved in the process of data collection and organization for those subsets. Data collection from these sites was a manual process that included site visits, in-person meetings, and data collection workshops, numerous digital communications via video calls and emails. The raw meter data for these sites was downloaded and provided to the technical team usually via emailing flat files. These raw data sources are not included in the data repository, however, the process of convergence, cleaning, and normalization is included in the subsequent subsections of this paper.

    ### Features

    [Source](https://github.com/buds-lab/building-data-genome-project-2/wiki/Metadata-features)

    | Column Name | Definition |
    |------------------------ |------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
    | `building_id` | Building code-name with the structure SiteID_SimplifiedUsage_UniqueName. |
    | `site_id` | Animal-code-name for the site. |
    | `building_id_kaggle` | Building ID used for the Kaggle competition (numeric). |
    | `site_id_kaggle` | Site ID used for the Kaggle competition (numeric). |
    | `primaryspaceusage` | Primary space usage of all buildings is mapped using the Energystar scheme building description types. |
    | `sub_primaryspaceusage` | Energystar scheme building description types subcategory. |
    | `sqm` | Floor area of building in square meters (m²). |
    | `sqft` | Floor area of building in square feet (sqft). |
    | `lat` | Latitude of building location to city level. |
    | `lng` | Longitude of building location to city level. |
    | `timezone` | Site's timezone. |
    | `electricity` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `hotwater` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `chilledwater` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `steam` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `water` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `irrigation` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `solar` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `gas` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
    | `industry` | Industry type corresponding to building. |
    | `subindustry` | More detailed breakdown of Industry type corresponding to building. |
    | `heatingtype` | Type of heating in corresponding building. |
    | `yearbuilt` | Year corresponding to when building was first constructed, in the format YYYY. |
    | `date_opened` | Date building was opened for use, in the format D/M/YYYY. |
    | `numberoffloors` | Number of floors corresponding to building. |
    | `occupants` | Usual number of occupants in the building. |
    | `energystarscore` | Rating of building corresponding to building energystar scheme (Energy Star Score). |
    | `eui` | Energy use intensity of the building (kWh/year/m²). |
    | `site_eui` | Energy (Consumed/Purchased) use intensity of the site (kWh/year/m²). |
    | `source_eui` | Total primary energy consumption normalized by area (Takes into account conversion efficiency of primary energy into secondary energy). |
    | `leed_level` | LEED rating of the building (Leadership in Energy and Environmental Design), most widely used green building rating system. |
    | `rating` | Other building energy ratings. |
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ### Meters Dictionary

    [Source](https://github.com/buds-lab/building-data-genome-project-2/wiki/Meters-data-features)

    #### Raw
    ---
    As the name says, these are the raw data sets, the original data for each meter. All energy meters are in kWh and all volume meters in litres. There is a data set for each kind of meter: electricity, hotwater, chilledwater, steam, water, irrigation, solar and gas. Each data set contains the timestamp in the format YYYY-MM-DD hh:mm:ss (local timezone) and one column per building with the meter reading. There is a reading per hour.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ### Weather Data

    #### Data Collection

    [Link for the details](https://github.com/buds-lab/building-data-genome-project-2/wiki/Weather-data-collection)

    #### Features

    | Column Name      | Definition                                                                                                                                                                           |
    | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `timestamp`      | Date and time in the format YYYY-MM-DD hh:mm:ss. Local timezone, DST is ignored.                                                                                                     |
    | `site_id`        | Animal-code-name for the site.                                                                                                                                                       |
    | `airTemperature` | The temperature of the air in degrees Celsius (ºC).                                                                                                                                  |
    | `cloudCoverage`  | Portion of the sky covered in clouds, in oktas.                                                                                                                                      |
    | `dewTemperature` | The dew point (the temperature to which a given parcel of air must be cooled at constant pressure and water vapor content in order for saturation to occur) in degrees Celsius (ºC). |
    | `precipDepth1HR` | The depth of liquid precipitation that is measured over a one hour accumulation period (mm).                                                                                         |
    | `precipDepth6HR` | The depth of liquid precipitation that is measured over a six hour accumulation period (mm).                                                                                         |
    | `seaLvlPressure` | The air pressure relative to Mean Sea Level (MSL) (mbar or hPa).                                                                                                                     |
    | `windDirection`  | The angle, measured in a clockwise direction, between true north and the direction from which the wind is blowing (degrees).                                                         |
    | `windSpeed`      | The rate of horizontal travel of air past a fixed point (m/s).                                                                                                                       |

    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ### Metadata Dictionary

    | Column Name | Description | Data Type | Notes |
    | :--- | :--- | :--- | :--- |
    | `building_id` | The ID of the building | `int` | |
    | `site_id` | The ID of the site | `int` | |
    | `latitude` | The latitude of the building | `float` | |
    | `longitude` | The longitude of the building | `float` | |
    | `elevation` | The elevation of the building | `float` | |
    | `year_built` | The year the building was built | `int` | |
    | `floor_area` | The floor area of the building | `float` | |
    """
    )
    return


@app.cell
def _(current_dir, os, pd):
    # data\raw\building-data-genome-project-2-master\metadata\metadata.csv
    metadata_path = os.path.join(current_dir, "data", "raw", "building-data-genome-project-2-master", "metadata", "metadata.csv")
    metadata_df = pd.read_csv(metadata_path)
    metadata_df.head()
    return


@app.cell
def _(current_dir, os, pd):
    ## Weather Data
    weather_path = os.path.join(current_dir, "data", "raw", "building-data-genome-project-2-master", "weather", "weather.csv")
    weather_df = pd.read_csv(weather_path)
    weather_df.head()
    return


@app.cell
def _(mo):
    mo.md(r"""## Weather Data Dictionary""")
    return


@app.cell
def _(current_dir, os, pd):
    electricity_path = os.path.join(current_dir, "data", "raw", "building-data-genome-project-2-master", "meter", "electricity.csv")
    electricity_df = pd.read_csv(electricity_path)
    electricity_df.head()
    return


@app.cell
def _(mo):
    mo.md(r"""## Data Catalog""")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
