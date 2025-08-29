# Condensation Simulation: Canonical Data Dictionary

This document provides the single, canonical source of truth for the data science workflow of the condensation risk simulation. It synthesizes findings from all project documents into a definitive map of inputs, transformations, and outputs.

| Input Field(s) & Source | Transformation / Calculation Logic | Output Field(s) & Description |
| :--- | :--- | :--- |
| **From Sensor Data:**<br>• Temperature (θ)<br>• Relative Humidity (φ)<br><br>**From Revit Model:**<br>• `IsExteriorElement` (flag)<br>• `IsGroundFloor` (flag)<br>• `linkedSensorIds` (list)<br>• Material `Layer thickness (d)`<br>• Material `Thermal conductivity (λ)`<br><br>**From User Configuration:**<br>• `SensorID` to `ElementID` mapping<br>• Material Overrides<br>• `Start/End Date` for analysis<br>• `Critical Surface Humidity (%)`<br>• `External Surface Resistance` | **1. Input Selection (Decision Matrix):**<br>A rule-based system selects the definitive Internal (θ_i) and External (θ_e) temperatures from available sensors based on element flags (`IsExterior`, `IsGroundFloor`) and sensor metadata (`IsIndoor`).<br><br>**2. Physics Calculation (ISO 13788):**<br>Using the selected temperatures, RH, and material properties, the backend calculates the required temperature factor (`f_Rsi,min`) and the actual temperature factor (`f_Rsi`) by stepping through the standard physics formulas (e.g., calculating thermal resistance, U-value, saturation pressure, etc.). The final check is `IF f_Rsi ≥ f_Rsi,min`. | **Primary Metrics:**<br>• **`Classification`**: A categorical result (`Safe`, `At Risk`, `Near Threshold`) based on the comparison of temperature factors.<br>• **`Margin to Failure`**: A numerical value (`f_Rsi - f_Rsi,min`) quantifying the safety margin.<br><br>**Data Persistence:**<br>• **`simulations` table**: A record of the complete run (inputs, parameters, outputs) is stored in the database.<br>• **IPFS CID**: The enriched model and simulation reports are exported to IPFS, yielding a final Content Identifier.<br><br>**Visualizations:**<br>• **Color-Coded Model**: Direct visualization of risk levels on Revit elements.<br>• **Analytical Charts**: A suite of graphs showing risk distribution, temperature analysis, etc. |

---

# Appendix: Analysis by Source Document

This section contains the detailed, step-by-step analysis of each source document, preserving the original context and traceability for how the canonical dictionary was derived.

## Analysis from Database Schema

| Input Field(s) & Source | Transformation / Calculation Logic | Output Field & Description |
| :--- | :--- | :--- |
| • `sensor_measurements.value` (where `metric`='temperature' & location is internal)<br>• `sensor_measurements.value` (where `metric`='relative_humidity' & location is internal) | Calculate the dew point temperature using a standard physics formula (e.g., a variation of the Magnus formula based on the provided temperature and relative humidity). | **`dew_point_temperature`**: (Float) The temperature (°C) at which the interior air would become saturated, causing water vapor to condense into liquid. |
| • `revit_elements` -> `materials.material_properties.thermal_resistance`<br>• `sensor_measurements.value` (where `metric`='temperature' & location is internal)<br>• `sensor_measurements.value` (where `metric`='temperature' & location is external) | Calculate the internal surface temperature (T_si) using the thermal resistance factor (R-value) of the material, as defined in the ISO 13788 standard. The calculation balances heat loss based on the temperature difference and the material's insulating properties. | **`internal_surface_temperature`**: (Float) The predicted temperature (°C) on the interior surface of the building component. |
| • `internal_surface_temperature` (calculated)<br>• `dew_point_temperature` (calculated) | Compare the two calculated temperatures for a given timestamp. `Risk = (internal_surface_temperature <= dew_point_temperature)` | **`condensation_risk`**: (Boolean) A `True`/`False` value indicating if conditions are met for condensation to occur. This serves as the primary target variable for classification models and risk assessment. |
| • `revit_element_id`<br>• `timestamp` | These fields are passed through the simulation to link the output back to the specific building element and time of the measurement. | **`revit_element_id`**, **`timestamp`**: (Identifiers) The primary keys that ensure each simulation result is traceable to its origin. |
| • All input values used for a specific run (e.g., temperatures, RH, thermal resistance). | Package the specific input values used for a single calculation into a structured JSON object. | **`simulation_parameters`**: (JSON) A record of the exact inputs for a given run, ensuring full reproducibility and allowing for detailed debugging of the simulation output. |

---

## Analysis from Product Requirements Document (PRD)

The PRD confirms and expands upon the data flow identified from the database schema.

| Input Field(s) & Source | Transformation / Calculation Logic | Output Field & Description |
| :--- | :--- | :--- |
| • **User Action**: Mapping of BIM `ElementId` to `SensorId`.<br>• **Data Source (Beta)**: A specific [Kaggle Dataset](https://www.kaggle.com/datasets/thanos07/housetemp/data) containing temperature and humidity.<br>• **Data Source (Production)**: Historical data from TimescaleDB, sourced from either real IoT sensors or public APIs (NOAA, OpenWeather). | The core transformation is the **"condensation risk simulation"**. The logic must be sufficient to explain *why* an element is at risk, not just that it is. | • **`simulation_result`**: A categorical result. The PRD specifies the values should correspond to colors: <br>  - **Green**: "OK" / No Risk <br>  - **Yellow**: Medium Risk <br>  - **Red**: High Risk<br>This is the primary output for visualization. |
| • The entire BIM model file.<br>• All `simulation_result` predictions and associated metadata. | The process of packaging the original model with the new cognitive metadata and predictions into a single exportable entity. | • **Enriched BIM Model**: The original model file augmented with simulation results.<br>• **IPFS CID**: The Content Identifier for the exported enriched model, ensuring traceability. |

---

## Analysis from Technical Design Document

The Design Document provides technical confirmation of the data flow and introduces key details about data storage and intended system behavior.

| Input Field(s) & Source | Transformation / Calculation Logic | Output Field & Description |
| :--- | :--- | :--- |
| • **`materials.metadata`**: The document specifies this JSONB field is the intended location for "physical and thermal properties relevant for simulations" (e.g., thermal resistance).<br>• **`telemetry` schema**: Confirmed as the source for time-series IoT data. | The simulation process is described as using "injected parameters and time-series data" to run environmental analyses. | • **`simulations` table**: The document explicitly states a requirement to "Store every simulation run (inputs, parameters, outputs) in a 'simulations' table". This is the designated persistence layer for all model outputs.<br>• **Revit Element Parameters**: A secondary output is the direct modification of the Revit model itself through "parameter updates, annotations, or overrides" to visualize the results. |

---

## Analysis from Simulation Rules & Decision Matrix

These documents provide the specific, low-level logic for the core simulation. They detail the feature engineering (input selection) and the exact physics-based formulas used in the transformation.

| Input Field(s) & Source | Transformation / Calculation Logic | Output Field & Description |
| :--- | :--- | :--- |
| • **From Revit Element**: `IsExteriorElement`, `IsGroundFloor`, `linkedSensorIds`.<br>• **From Sensor Metadata**: `IsIndoor`.<br>• **From Project Config**: Fallback indoor set-point (e.g., 20°C, 50% RH). | **Input Selection (Decision Matrix)**: A rule-based system selects the definitive `Internal Temperature (θ_i)` and `External Temperature (θ_e)` from available sensors based on element type and sensor location. This provides the core temperature gradient for the simulation. | • **`θ_i` (Internal Temperature)**: The selected internal temperature for the calculation.<br>• **`θ_e` (External Temperature)**: The selected external temperature for the calculation. |
| • **From Material Properties**: `Layer thickness (d)`, `Thermal conductivity (λ)`.<br>• **Constants**: `Critical Surface Humidity (φ_si,cr)`, `Internal/External surface resistance (R_si, R_se)`.<br>• **Selected Inputs**: `θ_i`, `θ_e`, `Internal RH (φ_i)`. | **Physics Calculation (ISO 13788)**:<br>1. Calculate `Thermal Resistance (R)` for each material layer (`R = d / λ`).<br>2. Calculate total `U-value`.<br>3. Calculate `Minimum Acceptable Surface Temperature (θ_si,min)` using saturation pressure formulas.<br>4. Calculate required `Temperature Factor (f_Rsi,min)`.<br>5. Calculate actual `Temperature Factor (f_Rsi)`.<br>6. Compare factors: `IF f_Rsi ≥ f_Rsi,min THEN Pass`. | • **`Classification`**: The final risk category, determined by comparing the actual vs. required temperature factors. The document specifies three levels: `Safe`, `At Risk`, `Near Threshold`.<br>• **`Margin to Failure`**: A numerical output (`f_Rsi - f_Rsi,min`) that quantifies how close the element is to the condensation threshold. This is a key metric for detailed analysis. |

---

## Analysis from User Manual

The User Manual provides the end-user's perspective on the data workflow, detailing the configurable inputs and the visualized outputs they interact with.

| Input Field(s) & Source | Transformation / Calculation Logic | Output Field & Description |
| :--- | :--- | :--- |
| • **User Action**: Manually mapping a `SensorID` to a Revit `ElementID`.<br>• **User Configuration**: Applying "Material Overrides" to change thermal properties for the simulation without altering the source model.<br>• **User-Set Parameters**: Defining the `Start/End Date`, `Critical Surface Humidity (%)`, and `External Surface Resistance` before running the analysis. | The user action of clicking **"Run Simulation"** triggers the backend calculation using all the user-defined parameters and mappings as inputs. | • **Visualized Risk Levels**: The primary output is the color-coded visualization applied directly to Revit elements, representing `At Risk`, `Near Threshold`, and `Safe` conditions.<br>• **Analytical Charts**: A suite of charts derived from the simulation results, including a `Risk Distribution` pie chart, `Temperature Analysis`, `U-Value Analysis`, and `Safety Analysis` graphs. |