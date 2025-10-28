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
    mo.md(r"""### Metadata Dictionary

    | Column Name | Description | Data Type | Notes |
    | :--- | :--- | :--- | :--- |
    | `building_id` | The ID of the building | `int` | |
    | `site_id` | The ID of the site | `int` | |
    | `latitude` | The latitude of the building | `float` | |
    | `longitude` | The longitude of the building | `float` | |
    | `elevation` | The elevation of the building | `float` | |
    | `year_built` | The year the building was built | `int` | |
    | `floor_area` | The floor area of the building | `float` | |

    """)
    return


@app.cell
def _(current_dir, os, pd):
    # data\raw\building-data-genome-project-2-master\metadata\metadata.csv
    metadata_path = os.path.join(current_dir, "data", "raw", "building-data-genome-project-2-master", "metadata", "metadata.csv")
    metadata_df = pd.read_csv(metadata_path)
    metadata_df.head()
    return


@app.cell
def _():
    ##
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
