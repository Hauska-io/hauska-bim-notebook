# Sustainable Building Tool by Energy Baseline: Case Study
_Rosaura Castrillón-Mendoza, Javier M. Rey-Hernández, Larry Castrillón-Mendoza and Francisco J. Rey-Martínez_

## **Problem:**

* The problem that the study is trying to solve centers on the **critical need for accurate, reliable, and statistically validated estimation of the energy baseline (EnBL)** in buildings to effectively support energy efficiency improvements and decarbonization efforts.

Here is a summary of the key problems addressed in the source:

### 1. Lack of Reliable Quantitative Benchmarks (EnBL)

The primary challenge is providing a trustworthy **quantitative benchmark (EnBL)** that acts as a foundational reference for energy management systems (EMSs).

*   The EnBL is necessary for the **quantification and juxtaposition of energy consumption levels** antecedent to and subsequent to the execution of energy efficiency measures.
*   Without a reliable baseline, assessing energy performance over time and estimating potential energy savings due to efficiency measures is complicated.
*   The research aims to proffer a **unified paradigm for an energy management system** meticulously tailored to public entities, which requires establishing accurate EnBLs for optimizing energy efficiency.

### 2. Inaccuracy Due to Model Selection and Data Quality

The precision of energy efficiency assessments is highly vulnerable to the model chosen and the quality of the data, which can lead to faulty projections.

*   The study investigates the problem that **model choice significantly influences energy consumption forecasts**, potentially resulting in the **overestimation or underestimation of savings**.
*   It addresses the issue of **data quality and measurement limitations** in real-world systems, specifically highlighting systematic errors arising from the **lack of calibration in installed meters** and **recurrent communication failures** that result in unrecorded measurements. These errors "significantly affect data analysis and the accuracy of forecasting models".
*   It also confronts the challenge of determining which variables are **statistically significant** for prediction, noting that models frequently neglect pivotal variables like occupancy.

### 3. Gaps in Statistical Validation and Regulatory Compliance

The regulatory landscape often lacks clear foundations for validating the EnBL, which the study seeks to address.

*   A core problem is ensuring that the selected EnBL is supported by **statistical validation** and allows for **reliable forecasts of future consumption levels**.
*   The study addresses **regulatory gaps** concerning the application of mathematical and statistical models required for compliance with standards like ISO 50001/50006 by ensuring that models satisfy requisite statistical assumptions (e.g., Linearity, Normality, Homoscedasticity, Independence, and Multicollinearity).

By comparing the performance of time series models, regression models (univariate and multivariate), and dynamic simulation, the research seeks to provide a **valuable framework for selecting appropriate methodologies** to enhance the transparency and reliability of energy performance assessments.

---

## **Critical Analysis and Discussions**

## Summary of the Discussion Section (Section 5)

The discussion primarily focuses on the **critical interplay between data availability, model selection, and statistical validation** necessary for accurate energy baseline (EnBL) estimation:

*   **Data Quality as a Limitation:** The most significant limitation is the **quality of data and the varying levels of measurement** available in buildings, which is highly dependent on the degree of monitoring present across different contexts and sectors.
*   **Model Selection Based on Data:** The choice of the appropriate EnBL model is contingent upon data availability.
    *   If a building only has access to **monthly billing data**, a **time series model** is deemed appropriate, serving as a starting point for energy management.
    *   If **real-time consumption data, weather variables, and occupancy-related factors** are available, **linear and multivariable regression models** are recommended, as they provide more accurate baseline estimates. Regression models yield more precise results by accounting for factors like climate conditions, occupancy levels, and equipment usage.
*   **Impact on Saving Calculations:** The models developed demonstrate that the model choice directly **influences the overestimation or underestimation of energy consumption forecasts**, which subsequently impacts energy saving calculations.
*   **Role of Statistical Validation:** **Statistical tests** are essential to determine which model best describes the facility's energy consumption trends and reflects credible energy performance improvement percentages. Statistical validation ensures the baseline is valid for setting energy saving targets.
*   **Model Flexibility:** The methodology allows for using different models tailored to the building’s needs and data resources, enabling the identification of initial savings that can be adjusted as monitoring systems evolve.
---

## Challenges and Limitations

The study identifies several practical and inherent limitations observed during the case study and model implementation:

*   **Data Precision Issues:** Issues related to **data precision** are recurrent and systemic in energy monitoring. These include:
    *   **Lack of calibration** in installed meters.
    *   **Recurrent communication failures** between meters and data management software, leading to unrecorded measurements (systematic errors). These errors significantly affect data analysis and forecasting model accuracy.
*   **Uncertainty in Relevant Variables:** There is inherent **uncertainty related to academic scheduling and the use of classrooms, auditoriums, and offices**, which complicates energy consumption predictions based on occupancy.
*   **Defining Baseline Boundaries:** Challenges arise in **defining the boundaries and ranges** used to establish the baseline, as this process must accurately account for building occupancy, seasonality, and the need to segment analysis periods based on operational activities.
*   **Statistical Model Validity:** The **limitation of statistical regression models** is that they are **only valid when certain assumptions are fulfilled** (such as linearity, normality, homoscedasticity, independence, and multicollinearity).
*   **Model Performance Variability:** While the daily baseline model performs well during normal operational months, it **struggles during periods of low occupancy** (e.g., July vacation), highlighting the difficulty in creating a single robust model for all operational periods.
---

## Missing and Gaps Addressed by the Methodology

The research explicitly attempts to address key gaps found in current practices and regulatory standards:

*   **Missing Statistical Validation Framework:** The study fills **regulatory gaps** related to the application of mathematical and statistical models required for norm compliance. It addresses the need for clear foundations for baseline validation that current standards often lack.
*   **Identifying Significant Variables:** The methodology utilizes **statistical tests** (such as $p$-value criteria) to address the gap of arbitrarily selecting variables. These tests are used to determine whether independent variables (like temperature, humidity, or occupancy) **significantly impact energy consumption** and should therefore be included in the model for normalization.
*   **Enhancing Trust in Predictions:** The robust validation of the EnBL through statistical analysis **increases confidence in energy saving predictions**, which is crucial for informed decision-making.
*   **Operational Context Analysis:** The use of dynamic simulation (EnergyPlus/Design Builder) provides the missing capability to analyze consumption broken down by item (e.g., Devices, Lighting, Refrigeration), which is necessary for identifying optimization strategies and informing the building's **operational carbon footprint (CO2 emissions)**.



## **Project Opportunity:** 

The main opportunities revolve around leveraging the superior predictive capabilities identified and creating solutions to mitigate the practical limitations encountered in real-world energy monitoring:

### 1. Developing Highly Accurate Predictive Modeling Services

The study validates that advanced methods are essential for precise forecasting:

*   **Implement Robust Multivariate Regression Models:** There is an opportunity to build predictive models that specifically incorporate and validate significant independent variables like **occupancy** and **outdoor humidity**, as the multivariate regression model achieved an adjusted **$R^2 = 0.9082$**. This addresses the noted deficiency where extant models frequently **neglect occupancy** as a pivotal variable.
*   **Offer Calibrated Dynamic Simulation as a Premium Service:** The dynamic simulation model, using EnergyPlus and Design Builder, proved to be the **most precise method**, achieving a remarkably low total annual error of **0.79%** when calibrated with experimental data. This high-precision modeling can be offered for new and existing buildings to establish highly reliable baselines and explore various operational scenarios.

### 2. Creating Tools for Enhanced Regulatory Compliance and Validation

The research highlights regulatory gaps concerning statistical proof and validation:

*   **Automated Statistical Validation Tool:** Develop a software component that rigorously performs the necessary statistical tests to substantiate the validity of baseline models. This tool would automatically check assumptions—such as **Linearity, Normality, Homoscedasticity, Independence, and Multicollinearity** (for multivariate models)—before the model is accepted as the EnBL. This fulfills the project need to address **regulatory gaps** related to mathematical models and compliance with standards like ISO 50001/50006.
*   **Variable Significance Testing Module:** Implement a feature that utilizes statistical tests (e.g., $p$-value criteria) to ensure that the independent variables selected for normalization (like temperature or radiation) are statistically **significant** before inclusion, thereby avoiding variables that reduce model validity.

### 3. Focusing on Data Quality and Anomaly Remediation

The practical challenges encountered in the case study represent direct targets for new products or features:

*   **Systematic Error Detection and Correction:** Develop algorithms aimed at identifying and mitigating the effects of common systematic errors, such as those arising from the **lack of calibration in installed meters** or **recurrent communication failures** leading to unrecorded measurements. These errors significantly affect forecasting model accuracy.
*   **Handling Low Occupancy/Seasonal Anomalies:** Since daily baseline models struggle during periods of **low occupancy** (like vacation months), there is an opportunity to create adaptive modeling features that automatically segment the analysis periods based on building operational activities and academic scheduling to maintain high forecast accuracy throughout the year.

### 4. Supporting Decarbonization and Optimization Strategies

The dynamic simulation methodology provides critical outputs beyond simple savings estimates:

*   **Integrated Carbon Footprint Reporting:** Utilize the simulation capability to provide detailed analysis of the building’s **operational carbon footprint (CO2 emissions)**. This output can position the solution as an essential instrument for meeting sustainability objectives.
*   **Detailed Consumption Breakdown for Optimization:** Leverage the simulation model to provide a clear **breakdown of electrical consumption by item** (e.g., Devices, Lighting, Refrigeration). This detailed insight is crucial for identifying specific optimization strategies and improving energy performance.


## Existing softwares
The provided source does not explicitly mention any existing software specifically dedicated to **energy anomaly detection**.

However, the paper identifies and utilizes several software programs essential for establishing the **Energy Baseline (EnBL)**, which is the foundational reference required to identify deviations or anomalies:

*   **Dynamic Simulation Software:**
    *   **EnergyPlus (V5, USDOE United States)** and **Design Builder (v7)** are used for dynamic simulation. Design Builder is used to model the building, and EnergyPlus is the calculation engine. These tools enable scenario analysis for various operational conditions and are crucial for obtaining the EnBL.
    *   The source also notes that **TRNSYS** and **Equest** are among other sophisticated software applications used for dynamic simulations in buildings.

*   **Statistical Software:**
    *   **RStudio (V7)** is the primary statistical software used to perform the rigorous analysis and validation of the baseline models (Time Series, Univariate, and Multivariate Regression). RStudio was used to calculate correlations among variables and validate the statistical assumptions necessary for the regression models.

*   **Data Management Software:**
    *   **Power Monitor-CGE (V7)** is the software used to report and store the energy monitoring data (active, reactive, and apparent power and energy) collected by the SCHNEIDER meters with 15-minute periodicity.

While the ultimate goal of establishing the EnBL is to facilitate the **expeditious identification of deviations from anticipated energy performance benchmarks**, the software mentioned serves the purpose of calculating and validating the *expected* performance, rather than specializing in anomaly notification.