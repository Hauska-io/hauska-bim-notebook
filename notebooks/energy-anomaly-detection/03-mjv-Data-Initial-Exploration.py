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
def _(mo):
    mo.md(r"""## Data Dictionary""")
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
