# Data Directory

This directory contains all data for the Hauska BIM Cognitive Tool project, following data science best practices.

## Directory Structure

```
data/
├── README.md          <- This file - dataset download instructions and documentation
├── external/          <- Data from third party sources (NOAA, OpenWeather, Kaggle, etc.)
├── interim/           <- Intermediate data that has been transformed
├── processed/         <- The final, canonical data sets for modeling
└── raw/               <- The original, immutable data dump (large datasets excluded from Git)
```

## Data Pipeline Flow

1. **Raw Data** → Download from external sources, store in `raw/`
2. **Interim Data** → Cleaned and preprocessed data, stored in `interim/`
3. **Processed Data** → Final datasets ready for modeling, stored in `processed/`

## Large Datasets (Excluded from Git)

The following large datasets are **NOT stored in Git** to keep the repository lightweight. They must be downloaded separately:

### Building Data Genome Project 2 (BDG2)

**Purpose:** Energy consumption data for Energy Anomaly Detection feature

**Download Instructions:**

1. Visit: https://github.com/buds-lab/building-data-genome-project-2
2. Download the repository as ZIP or clone it
3. Extract to: `data/raw/building-data-genome-project-2-master/`

**Dataset Details:**

- **Size:** ~19.5 MB (weather data alone)
- **Content:** 3,053 energy meters from 1,636 buildings (2016-2017)
- **Frequency:** Hourly measurements
- **Meter Types:** Electricity, heating/cooling water, steam, irrigation
- **Citation:** Miller, C., et al. "The Building Data Genome Project 2, energy meter data from the ASHRAE Great Energy Predictor III competition." Scientific Data 7, 368 (2020)

**Files Structure:**

```
building-data-genome-project-2-master/
├── metadata/
│   └── metadata.csv          <- Building metadata (1,636 buildings)
├── meter/
│   ├── electricity.csv       <- Electricity consumption data
│   ├── chilledwater.csv      <- Chilled water consumption
│   ├── gas.csv              <- Gas consumption
│   ├── hotwater.csv         <- Hot water consumption
│   ├── steam.csv            <- Steam consumption
│   ├── irrigation.csv       <- Irrigation water consumption
│   └── water.csv            <- Water consumption
└── weather/
    └── weather.csv           <- Weather data (outdoor temperature, etc.)
```

### LEAD Dataset

**Purpose:** Lead contamination data for environmental analysis

**Download Instructions:**

1. Visit: https://github.com/samy101/lead-dataset.git
2. Download the repository as ZIP or clone it
3. Extract to: `data/raw/lead-dataset-main/`

**Dataset Details:**

- **Content:** Lead contamination data with anomaly annotations
- **Features:** Environmental and contamination metrics
- **Use Case:** Anomaly detection and environmental risk assessment

## Energy Anomaly Detection Data Requirements

For the Energy Anomaly Detection feature (Week 1), you need:

### Data Preconditions Gate

- **Energy consumption streams:** ≥30 days per meter/space
- **Missing data rate:** ≤10% after resampling
- **Units confirmed:** All kWh/kW standardized
- **Timestamps:** Standardized to ISO-8601
- **Sensor IDs:** Mapped to project element IDs

### Required Data Sources

1. **Energy Data:** `building-data-genome-project-2-master/meter/electricity.csv`
2. **Weather Data:** `building-data-genome-project-2-master/weather/weather.csv`
3. **Building Metadata:** `building-data-genome-project-2-master/metadata/metadata.csv`

## Data Quality Standards

All datasets must meet the following quality standards:

- **Completeness:** ≤10% missing data after preprocessing
- **Consistency:** Standardized units and formats
- **Accuracy:** Validated against source documentation
- **Traceability:** Complete audit trail of all transformations

## Data Processing Guidelines

1. **Never modify raw data** - always work with copies
2. **Document all transformations** in notebooks
3. **Use version control** for processed datasets
4. **Maintain data lineage** from raw to processed
5. **Follow naming conventions** for consistency

## Getting Started

1. **Download the required datasets** using the instructions above
2. **Verify data structure** matches the expected format
3. **Check data quality** using the validation notebooks
4. **Follow the data pipeline** from raw → interim → processed

## Support

For questions about data requirements or processing:

- Check the project Memory Bank: `memory-bank/`
- Review the Energy Anomaly Detection plan: `notebooks/energy-anomaly-detection/01-mjv-plan.py`
- Consult the thermal comfort data processing patterns for reference

---

**Note:** Large datasets are stored locally only and excluded from Git to maintain repository performance. Always download datasets separately when setting up the project.
