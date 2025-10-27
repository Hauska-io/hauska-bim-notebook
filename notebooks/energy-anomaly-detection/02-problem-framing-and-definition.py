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


if __name__ == "__main__":
    app.run()
