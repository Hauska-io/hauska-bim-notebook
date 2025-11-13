# Hauska BIM Cognitive Tool

> **⚠️ PROJECT STATUS: PAUSED FOR STRATEGIC REALIGNMENT**
>
> This project is currently paused and maintained as an internal resource for future reference. All completed work (Thermal Comfort analysis, data quality framework, standards compliance) is preserved and documented. See [`PROJECT_STATUS_AND_HANDOFF.md`](PROJECT_STATUS_AND_HANDOFF.md) for complete project status, achievements, and resumption checklist.

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>
<a target="_blank" href="https://github.com/topics/data-science">
    <img src="https://img.shields.io/badge/Data%20Science-Project-blue?logo=python" />
</a>

A **Data Science project** that creates a Revit add-in to enhance BIM models with contextual environmental intelligence through predictive analytics and machine learning. **[Project currently paused - see status document for details]**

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

## 📋 Quick Links

- **[Project Status & Handoff Document](PROJECT_STATUS_AND_HANDOFF.md)** - Complete project status, achievements, and resumption guide
- **[Thermal Comfort (COMPLETE)](notebooks/thermal-comfort/)** - Production-ready thermal comfort analysis
- **[Energy Anomaly Detection (IN PROGRESS)](notebooks/energy-anomaly-detection/)** - Week 1 data exploration
- **[Documentation](docs/)** - Technical documentation and compliance standards

## Getting Started

### 1. **Project Overview** (Start Here)

- Read this README.md for the high-level project structure
- Review the [Project Status & Handoff Document](PROJECT_STATUS_AND_HANDOFF.md) for complete project status, achievements, and resumption guide
- Check technical documentation in `docs/` for detailed specifications

**This is a Data Science project** - you'll be working with:

- Time-series environmental data analysis and processing
- Machine learning models for risk assessment
- Data pipelines and ETL processes
- Predictive analytics for building performance

### 2. **Development Environment Setup**

```bash
# Install dependencies and create virtual environment using uv
uv sync

# Activate the virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# uv sync automatically installs all dependencies from pyproject.toml
# including the project package in editable mode
```

### 3. **Understanding the Project Context**

- **Project Status & Overview:** See [Project Status & Handoff Document](PROJECT_STATUS_AND_HANDOFF.md)
- **Technical Documentation:** Review `docs/` directory for detailed specifications
- **Data Pipeline:** See `data/README.md` for dataset information and processing guidelines

### 4. **Current Work Focus**

- **Project Status:** See [Project Status & Handoff Document](PROJECT_STATUS_AND_HANDOFF.md) for current status and next steps
- **Resumption Checklist:** Review the handoff document for detailed resumption guidance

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

- **UV Environment:** `uv.lock` & `pyproject.toml` - Dependency management and virtual environment
- **Python Package:** `pyproject.toml` - Project metadata, dependencies, and build configuration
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

1. Set up the virtual environment using `uv sync`
2. Review the [Project Status & Handoff Document](PROJECT_STATUS_AND_HANDOFF.md) to understand the project context
3. Check technical documentation in `docs/` for detailed specifications
4. Review completed work in `notebooks/thermal-comfort/` for reference
5. Follow the resumption checklist in the handoff document if resuming development

## Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── pyproject.toml     <- Project configuration file with dependencies and package metadata
├── uv.lock            <- UV lock file for reproducible dependency management
├── setup.cfg          <- Configuration file for flake8
├── environment.yml    <- Legacy conda environment file (deprecated, use uv sync instead)
│
├── data               <- **Data storage following data science best practices**
│   ├── README.md      <- Dataset download instructions and data pipeline documentation
│   ├── external       <- Data from third party sources (NOAA, OpenWeather, Kaggle, etc.)
│   ├── interim        <- Intermediate data that has been transformed
│   ├── processed      <- The final, canonical data sets for modeling
│   └── raw            <- The original, immutable data dump (large datasets excluded from Git)
│
├── docs               <- **Project documentation and specifications**
│   ├── docs/
│   │   ├── getting-started.md              <- Getting started guide
│   │   └── index.md                       <- Documentation index
│   ├── mkdocs.yml                         <- MkDocs configuration
│   ├── README.md                          <- Documentation README
│   └── thermal_comfort_assumptions_and_compliance.md <- Thermal comfort standards
│
├── hauska_bim_cognitive_tool   <- **Data science package with ML pipelines**
│   ├── __init__.py             <- Makes hauska_bim_cognitive_tool a Python module
│   ├── config.py               <- Store useful variables and configuration
│   ├── dataset.py              <- Scripts to download or generate data (SQL integration)
│   ├── features.py             <- Code to create features for modeling
│   ├── modeling
│   │   ├── __init__.py
│   │   ├── predict.py          <- Code to run model inference with trained models
│   │   └── train.py            <- Code to train models
│   ├── plots.py                <- Code to create visualizations
│   └── thermal_comfort/        <- **Thermal Comfort Analysis Module (COMPLETED)**
│       ├── __init__.py         <- Thermal comfort module initialization
│       ├── config.py           <- Thermal comfort configuration and parameters
│       ├── data_validation.py  <- Data quality validation and preprocessing
│       ├── pmv_ppd.py          <- PMV/PPD calculation engine (Fanger's equations)
│       └── visualization.py    <- Thermal comfort visualization and reporting
│
├── notebooks          <- **Marimo notebooks for data science** (EDA, modeling, analysis)
│   └── .cursor/rules  <- Marimo-specific Cursor Rules
│
├── models             <- **Trained ML models, model predictions, and model summaries**
│
├── notebooks          <- **Marimo notebooks for data science workflows**
│   ├── condensation-risk-simulation/
│   │   └── 01-Data_Validation_and_ETL_Checks.py <- Condensation risk data validation
│   ├── soil-analysis/
│   │   └── condensation-risk-mock-up-visualization-layout-enhanced.py <- Soil analysis mockup
│   └── thermal-comfort/        <- **Thermal Comfort Analysis Notebooks (COMPLETED)**
│       ├── 01-mj-Data_Validation_and_ETL_Checks.py    <- Data validation and preprocessing
│       ├── 02-mj-PMV_PPD_Calculation.py               <- PMV/PPD calculations and analysis
│       ├── 03-mj-Combined_01_and_02_notebooks.py     <- Combined validation and calculation
│       ├── 03-mj-EDA.py                              <- Exploratory Data Analysis
│       ├── 04-mj-Prototype_Zone_Report.py           <- Interactive zone reporting system
│       ├── layouts/
│       │   └── slides.slides.json                    <- Slide layout configuration
│       └── slides.py                                <- Presentation slides
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── environment.yml    <- Conda environment specification with all dependencies
│
└── tests              <- **Test suite and validation**
    └── test_data.py           <- Data validation tests
```

### **Notebook Naming Convention (Thermal Comfort)**

The thermal comfort notebooks follow a systematic naming pattern:

- **`01-mj-`**: Data validation and ETL checks
- **`02-mj-`**: PMV/PPD calculations and thermal comfort analysis
- **`03-mj-`**: Combined workflows and EDA
- **`04-mj-`**: Prototype zone reports and stakeholder presentations

### **Data Pipeline Flow**

1. **External** → Raw sensor CSV files from House Temperature Dataset
2. **Interim** → Cleaned data with physics bounds validation and time gap interpolation
3. **Processed** → Final thermal comfort metrics (PMV/PPD) ready for analysis

### **Major Milestone: Thermal Comfort Implementation (COMPLETED)**

✅ **Week 1-2 Complete**: Full thermal comfort analysis system implemented with:

- Complete PMV/PPD calculation engine using Fanger's equations
- Space-level rollup analysis with performance ranking
- Interactive zone reporting system for stakeholder validation
- Comprehensive data quality management with DQL (Data Quality Log)
- Professional visualizations and export capabilities

## Marimo Notebook Usage Guide

This section provides instructions for using the thermal comfort analysis notebooks in Marimo.

### **Prerequisites**

1. **Environment Setup**: Ensure you have the virtual environment activated:

   ```bash
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

2. **Marimo Server**: Start the Marimo server:

   ```bash
   marimo run notebooks/thermal-comfort/
   ```

3. **Data Availability**: Verify that data files are present in `data/external/` directory

### **Quick Start**

For detailed workflow instructions, see: **[Thermal Comfort Notebook Workflow](notebooks/thermal-comfort/README.md)**

### **Interactive Features**

- **UI Controls**: Date range selection, comfort thresholds, zone filtering
- **Data Quality Management**: DQL tracking, physics bounds validation
- **Export Capabilities**: CSV exports and PDF report generation

### **Notebook Overview**

The thermal comfort analysis follows a systematic workflow:

1. **`01-mj-Data_Validation_and_ETL_Checks.py`** - Data quality assessment and preprocessing
2. **`02-mj-PMV_PPD_Calculation.py`** - Thermal comfort calculations using Fanger's equations
3. **`03-mj-EDA.py`** - Exploratory data analysis and visualization
4. **`04-mj-Prototype_Zone_Report.py`** - Interactive zone reporting system

### **Key Outputs**

- **PMV/PPD Metrics**: Thermal comfort analysis using ASHRAE 55-2023 standards
- **Zone Performance Rankings**: Space-level comfort assessment and optimization insights
- **Interactive Reports**: Stakeholder-ready dashboards and PDF exports
- **Data Quality Logs**: Complete audit trail for all data processing operations

---
