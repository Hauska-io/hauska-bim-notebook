import marimo

__generated_with = "0.16.3"
app = marimo.App(layout_file="layouts/slides.slides.json")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # Thermal Comfort Zone Report Prototype Demo 

    <!-- Video -->
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    **Diagram**

    #IoT Sensors ➡ Simulation ➡ Revit ➡ **DASHBOARD** ➡ PDF Report

    <!-- Note:
    The followings are not part of the demo video
    - IoT Sensors
    - Simulations
    - Revit -->
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Purpose

    The purpose of this demo is to present the results of our thermal comfort analysis in two forms: an interactive dashboard and a standardized PDF report.
    This MVP is focused on communicating insights clearly to stakeholders, showing how comfort data can be explored interactively and packaged into a formal report. The goal is to demonstrate the reporting workflow. We are not running simulations live here; instead, we are presenting the results that have already been computed.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Demo Dashboard

    Link:

    https://molab.marimo.io/notebooks/nb_DAK7jeTEShXZLBVPfAMdeg/app
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## ⚠️ Limitations of the Demo

    - This is a proof-of-concept. The data here comes from current IoT dataset (Kaggle House Temperature), not live feeds.

    - The dashboard is scoped to thermal comfort only, while other green initiatives will be layered in later.

    - Revit integration will bring full 3D context in the next phase.
    And while the PDF today is text-and-tables first, it will be expanded with visual overlays and Revit snapshots in production.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Next Steps

    The most valuable outcome from this demo is your feedback. We’d like you to:

    - **Test the dashboard** — interact with the filters, explore different zones, and try generating the PDF.

    - **Validate usefulness** — tell us if the outputs align with your decision-making needs.

    - **Suggest improvements** — let us know if sections should be added, simplified, or removed in the report.

    - **Identify missing insights** — are there metrics or visuals you expect but don’t see yet?
    """
    )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
