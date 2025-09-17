# Hauska BIM Cognitive Tool

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>
<a target="_blank" href="https://github.com/topics/data-science">
    <img src="https://img.shields.io/badge/Data%20Science-Project-blue?logo=python" />
</a>

A **Data Science project** that creates a Revit add-in to enhance BIM models with contextual environmental intelligence through predictive analytics and machine learning.

## Data Science Focus

This project applies **machine learning and predictive analytics** to building information modeling (BIM):

- **Environmental Data Analysis:** Time-series analysis of temperature, humidity, and environmental conditions
- **Predictive Modeling:** Condensation risk assessment and environmental forecasting
- **Data Pipeline:** ETL processes for IoT sensor data and environmental datasets
- **Simulation Engine:** Physics-based and ML-enhanced building performance simulations
- **Data Visualization:** Interactive dashboards and 3D model enrichment

### Core Data Science Components:
- **Time-Series Analysis:** Historical environmental data processing
- **Risk Assessment Models:** Condensation prediction algorithms
- **Data Integration:** IoT sensor data + BIM model mapping
- **Predictive Analytics:** Environmental condition forecasting
- **Model Deployment:** Integration with Revit through C# add-in

## Getting Started

### 1. **Project Overview** (Start Here)
- Read this README.md for the high-level project structure
- Review the [Project Brief](memory-bank/projectbrief.md) for core requirements and goals
- Check [Current Status](memory-bank/progress.md) to understand what's working and what's being built

**This is a Data Science project** - you'll be working with:
- Time-series environmental data analysis and processing
- Machine learning models for risk assessment
- Data pipelines and ETL processes
- Predictive analytics for building performance

### 2. **Development Environment Setup**
```bash
# Create conda environment from environment.yml
conda env create -f environment.yml
conda activate hauska-bim

# The environment includes all dependencies including the project package (-e .)
# No need to run pip install -r requirements.txt (not used in this project)
```

### 3. **Understanding the Project Context**
- **Why this project exists:** [Product Context](memory-bank/productContext.md)
- **How it's built:** [System Patterns](memory-bank/systemPatterns.md)
- **What technologies are used:** [Tech Context](memory-bank/techContext.md)

### 4. **Current Work Focus**
- **What's happening now:** [Active Context](memory-bank/activeContext.md)
- **What to work on next:** Check the immediate next steps

### 5. **Development Guidelines**
The project uses Cursor Rules that automatically apply based on where you're working:
- **Working in `notebooks/`** → Marimo development rules apply automatically
- **Working in `hauska_bim_cognitive_tool/`** → Data science workflow rules apply
- **Working in `docs/`** → Documentation standards apply
- **Project-wide rules** → Always active from `.cursor/rules/`

### 6. **Key Project Commands**
```bash
make data          # Download/generate data
make train         # Train models
make test          # Run tests
```

### 7. **Project Dependencies**
- **Conda Environment:** `environment.yml` - Complete environment with all dependencies
- **Python Package:** `pyproject.toml` - Project metadata and build configuration
- **Development Tools:** Black (code formatting), Flake8 (linting), isort (import sorting)

### 8. **Data Science Skills & Technologies**
- **Python:** Primary language for data processing and ML
- **Marimo:** Reactive notebooks for data science workflows
- **Pandas/NumPy:** Data manipulation and numerical computing
- **Scikit-learn:** Machine learning models and preprocessing
- **Matplotlib/Plotly:** Data visualization and interactive charts
- **TimescaleDB:** Time-series data storage and analysis
- **PostgreSQL:** Relational data management

### 9. **Next Steps for New Contributors**
1. Set up the conda environment using `environment.yml`
2. Read the Memory Bank files to understand the project context
3. Check the current active context to see what's being worked on
4. Start with the appropriate Cursor Rules for your work area
5. Join the beta testing phase or contribute to the next development priorities

## Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── .cursor/rules      <- Cursor Rules for development practices (project-wide)
├── memory-bank        <- Project memory and context management
├── data               <- **Data storage following data science best practices**
│   ├── external       <- Data from third party sources (NOAA, OpenWeather, Kaggle, etc.)
│   ├── interim        <- Intermediate data that has been transformed
│   ├── processed      <- The final, canonical data sets for modeling
│   └── raw            <- The original, immutable data dump
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│   └── .cursor/rules  <- Documentation-specific Cursor Rules
│
├── models             <- **Trained ML models, model predictions, and model summaries**
│
├── notebooks          <- **Marimo notebooks for data science** (EDA, modeling, analysis)
│   └── .cursor/rules  <- Marimo-specific Cursor Rules
│
├── pyproject.toml     <- Project configuration file with package metadata for 
│                         hauska_bim_cognitive_tool and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── environment.yml    <- Conda environment specification with all dependencies
│
├── setup.cfg          <- Configuration file for flake8
│
└── hauska_bim_cognitive_tool   <- **Data science package** with ML pipelines
    ├── .cursor/rules  <- Data science workflow Cursor Rules
    ├── __init__.py             <- Makes hauska_bim_cognitive_tool a Python module
    ├── config.py               <- Store useful variables and configuration
    ├── dataset.py              <- Scripts to download or generate data (SQL integration)
    ├── features.py             <- Code to create features for modeling
    ├── modeling                
    │   ├── __init__.py 
    │   ├── predict.py          <- Code to run model inference with trained models          
    │   └── train.py            <- Code to train models
    └── plots.py                <- Code to create visualizations
```

--------

