# Thermal Comfort Analysis Workflow

This guide provides detailed instructions for using the thermal comfort analysis notebooks in Marimo. These notebooks implement a complete thermal comfort analysis pipeline using PMV/PPD calculations and ASHRAE 55-2023 standards.

## Quick Start

1. **Start Marimo Server**:
   ```bash
   marimo run notebooks/thermal-comfort/
   ```

2. **Execute notebooks in order**: 01-mj- → 02-mj- → 03-mj- → 04-mj-

3. **For detailed workflow**: Continue reading this guide

## Notebook Workflow (Execute in Order)

### **1. Data Validation & ETL Checks** (`01-mj-Data_Validation_and_ETL_Checks.py`)

**Purpose**: Data quality assessment and preprocessing for thermal comfort analysis

**Key Features**:
- **Per-sensor data validation**: Each sensor processed individually to eliminate artificial gap detection
- **RH physics bounds cleaning**: Cap values >100% to 100%, clip values <0% to 0%
- **Time gap detection and interpolation**: Linear interpolation for gaps ≤24 hours, flagging for gaps >24 hours
- **Data Quality Log (DQL) tracking**: Complete audit trail for all data cleaning operations
- **Comprehensive validation**: Coverage analysis, missing data assessment, and quality scoring

**Expected Output**: 
- Cleaned sensor data in `data/interim/` directory
- DQL entries saved to `data/interim/dql_entries.json`
- Individual sensor files: `{sensor}_cleaned.csv`

**Key Sections**:
1. **Thermal Comfort Definitions & Assumptions**: PMV/PPD terminology, ASHRAE 55-2023 standards
2. **Data Dictionary & Standards Compliance**: Input schema, field requirements, compliance levels
3. **Data Loading and Preprocessing**: Per-sensor processing, column standardization
4. **Data Validation**: Individual sensor validation with quality assessment
5. **Data Quality Summary**: Comprehensive quality scoring and recommendations
6. **Data Cleaning**: Tier 1 cleaning playbook implementation
7. **DQL Management**: Save, load, and export data quality logs
8. **Export Cleaned Data**: Individual sensor files for downstream analysis

### **2. PMV/PPD Calculations** (`02-mj-PMV_PPD_Calculation.py`)

**Purpose**: Thermal comfort analysis using Fanger's equations and ASHRAE 55-2023 standards

**Key Features**:
- **Feature Engineering**: Add missing thermal comfort parameters (mrt_c, clo, met, room_id, zone_id)
- **Space-specific metabolic rates**: Dynamic met values based on actual sensor names (bedrooms: 1.0 met, kitchen: 1.4 met, etc.)
- **PMV/PPD calculations**: Using Fanger's equations with engineered DataFrame features
- **Comfort band classification**: ASHRAE 55-2023 comfort bands (comfortable, cool, warm, etc.)
- **Space-level rollup analysis**: Performance ranking and comfort assessment

**Expected Output**: 
- Thermal comfort metrics for all sensor zones
- Space-level rollup analysis with performance ranking
- Individual CSV files: `{sensor}_thermal_comfort.csv`

**Key Sections**:
1. **Feature Engineering**: Add mrt_c, clo, met, room_id, zone_id with space-specific values
2. **Complete Input Data Schema**: Validate all required fields for PMV/PPD calculations
3. **PMV/PPD Calculations**: Core thermal comfort analysis using engineered features
4. **Comfort Analysis Results**: Overall statistics and comfort distribution
5. **Space-Level Rollup Analysis**: Zone performance ranking and metrics
6. **Export Results**: Per-sensor thermal comfort CSV files

### **3. Exploratory Data Analysis** (`03-mj-EDA.py`)

**Purpose**: Comprehensive data exploration and visualization for stakeholder insights

**Key Features**:
- **Data profiling**: Quality assessment across 8 sensor zones
- **Univariate distributions**: Histograms and KDE plots for all thermal metrics
- **Time series analysis**: Daily patterns and trends for all zones
- **Correlation analysis**: Heatmaps and scatter plots showing thermal relationships
- **Zone comparison analysis**: Overlayed daily profiles and boxplot comparisons

**Expected Output**: 
- Complete analytical foundation with insights
- Professional visualizations for stakeholder presentation
- Data patterns and relationships identified

**Key Sections**:
1. **Data Profiling**: Summary statistics and data quality assessment
2. **Univariate Distributions**: Histograms and boxplots for thermal metrics
3. **Time Series Analysis**: Daily profiles for all zones (bath, garage, kitchen, office, yard, bedrooms)
4. **Correlation Analysis**: Heatmaps and scatter plots for thermal comfort relationships
5. **Zone Comparisons**: Overlayed daily profiles and boxplot comparisons by zone
6. **EDA Summary**: Key insights and next steps

### **4. Prototype Zone Reports** (`04-mj-Prototype_Zone_Report.py`)

**Purpose**: Interactive zone reporting system for stakeholder validation and decision-making

**Key Features**:
- **Interactive UI controls**: Date range selection, comfort threshold adjustment, zone filtering
- **Zone-level aggregation**: Percentage hours within 80% PPD threshold
- **Performance ranking**: Zones sorted by thermal comfort performance
- **Top driver identification**: Primary factors causing thermal discomfort
- **Comfort flag system**: Visual indicators (🟢 ≥80%, 🟠 70-80%, 🔴 <70%)
- **Collapsible comprehensive report**: PDF-ready structure with detailed analysis

**Expected Output**: 
- Stakeholder-ready zone reports and visualizations
- Interactive dashboard for exploration
- PDF-ready comprehensive reports

**Key Sections**:
1. **Interactive Controls**: Date range, sorting, threshold adjustment
2. **Zone Report Generation**: Aggregated metrics with comfort flags
3. **Data Exports**: CSV and PDF export capabilities
4. **Comprehensive Report**: Cover page, executive summary, problem zones, visualizations
5. **Revit Integration**: Placeholder for future BIM integration
6. **Appendix**: Metadata, technical specifications, report generation details

## Interactive Features

### **UI Controls (Notebook 04)**
- **Date Range Selection**: Filter analysis by specific time periods
- **Comfort Threshold**: Adjust PPD threshold for comfort assessment (default: 20%)
- **Zone Selection**: Focus on specific zones or spaces
- **Sorting Options**: Sort by % Hours within 80% PPD, Avg PMV, or Top Driver
- **Comprehensive Report Toggle**: Show/hide detailed analysis sections

### **Data Quality Management**
- **DQL Tracking**: All data cleaning operations logged with full audit trail
- **Physics Bounds**: Automatic validation of humidity values (0-100%)
- **Time Gap Handling**: Smart interpolation for missing data periods
- **Export Capabilities**: Individual CSV files for each sensor zone

## Output Interpretation

### **PMV (Predicted Mean Vote)**
- **Range**: -3 (cold) to +3 (hot)
- **Comfort Band**: -0.5 to +0.5 (ASHRAE 55-2023)
- **Interpretation**: Closer to 0 indicates better thermal comfort

### **PPD (Predicted Percentage Dissatisfied)**
- **Range**: 0% to 100%
- **Comfort Threshold**: ≤20% (80% satisfaction rate)
- **Business Impact**: Higher PPD indicates areas needing HVAC optimization

### **Zone Performance Ranking**
- **Metric**: Mean PMV (closer to 0 is better)
- **Use Case**: HVAC tuning, energy optimization, maintenance prioritization
- **Actionable Insights**: Identify problem zones for targeted improvements

## Troubleshooting

### **Common Issues**
1. **Marimo Variable Conflicts**: Ensure unique variable naming in each cell
2. **Data Loading Errors**: Check file paths and column mapping in `standardize_column_names()`
3. **Memory Issues**: Use data sampling for large datasets in visualization cells
4. **Display Problems**: Consolidate multiple `mo.md()` calls into single blocks

### **Data Quality Issues**
- **Missing Data**: Check `data/interim/dql_entries.json` for cleaning logs
- **Invalid Values**: Verify physics bounds cleaning in data validation notebook
- **Time Gaps**: Review gap detection and interpolation results

### **Performance Optimization**
- **Large Datasets**: Use data sampling in visualization cells
- **Memory Management**: Process sensors individually rather than concatenating
- **Display Optimization**: Consolidate markdown output for better performance

## Stakeholder Presentation

### **Using Prototype Zone Reports**
1. **Start with Overview**: Use main dashboard for high-level zone performance
2. **Drill Down**: Select specific zones and date ranges for detailed analysis
3. **Generate Reports**: Toggle comprehensive report for PDF-ready documentation
4. **Export Data**: Use individual CSV exports for further analysis

### **Key Metrics to Highlight**
- **Overall Comfort Percentage**: % of time zones meet comfort standards
- **Problem Zones**: Areas with highest PPD values requiring attention
- **Performance Ranking**: Zones sorted by thermal comfort performance
- **Data Quality**: DQL entries showing data reliability and cleaning operations

## Next Steps

After completing the thermal comfort analysis:

1. **Review Results**: Analyze zone performance and identify improvement opportunities
2. **Export Data**: Save thermal comfort metrics for further analysis
3. **Stakeholder Validation**: Use prototype reports for decision-making
4. **Iterate**: Refine analysis based on feedback and additional data

## Technical Specifications

- **Comfort Standard**: ASHRAE 55-2023
- **PMV Calculation**: ISO 7730 (Fanger's equations)
- **Data Source**: House Temperature Dataset (Static)
- **Analysis Tool**: Hauska BIM Cognitive Tool v1.0
- **Export Formats**: CSV, PDF (Browser Print)

## Support

For technical issues or questions about the thermal comfort analysis workflow, refer to:
- Main project README.md for environment setup
- Individual notebook documentation for specific features
- Memory Bank files for project context and technical decisions
