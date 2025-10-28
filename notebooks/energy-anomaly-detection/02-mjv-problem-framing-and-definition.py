import marimo

__generated_with = "0.17.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # Problem Framing & Context Definition

    * **Clarify business goals**: energy efficiency, anomaly alerts, design intelligence
    * **Define stakeholders**: architects, engineers, facility managers
    * Translate goals to **data questions**:
      * What does _normal_ energy behavior look like?
      * When and where do deviations occur?
      * How can we quantify cost or design impact?
    * Define **success metrics**:
      * Technical: precision/recall for anomalies
      * Business: % energy saved, cost reduction, # actionalble insights.
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Brain Dump

    * Since the problem of datasets we have on the House Temperature Dataset is missing appropriate features for the Energy Anomaly Detection, we can get the data for our residential prototype that is closely related with its climate and location and floor area from either the two following sources for our residential:
      * https://www.kaggle.com/competitions/ashrae-energy-prediction/data
      * https://github.com/buds-lab/building-data-genome-project-2
    """
    )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
