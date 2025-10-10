# Energy baseline prediction for buildings
_Irfan Qaisar, Qianchuan Zhao_

## **Problem:**

* **Global Energy Crisis**: Energy demand is increasing exponentially worldwide due to a growing population and rising living standards. These developments contribute to increased carbon emissions, a significant cause of climate change

* **Building Consumption**: More specifically, buildings alone utilize more than 40% of all energy generated worldwide. Consumption is predicted to grow significantly in both developed and developing countries

---

## **Critical Analysis and Discussions**

### Discussion

The RRL-02.pdf paper provides a critical analysis by systematically examining the **advantages, limitations, and essential tradeoffs** of various energy baseline prediction methodologies.

### 1. Analysis of Modeling Approaches (Section 2)

The review critically assesses the three primary approaches for estimating energy baselines:

| Approach | Advantages | Critical Limitations/Challenges |
| :--- | :--- | :--- |
| **Physical Modeling (White-Box)** | Provides flexibility and capacity to simulate retrofitting measures. | **Requires extensive, often inaccessible input data** (e.g., geometric, meteorological, occupant behavior); it is **time-consuming** and requires **specialist effort**. |
| **Data-Driven Modeling (Black/Gray-Box)** | Eliminates the need for complicated physical models. | Model development depends on available historical data; **data privacy and commercial interests often make data collection difficult**, reducing the quality of findings. |
| **Hybrid Approach** | Suggested specifically **to reap the benefits** of both physical and data-driven models. | Combines different model types (e.g., data-driven based physical models or physics based data-driven models). |

### 2. Critical Discussion of Data-Driven Algorithms (Section 3)

The paper compares the performance and complexity of prominent data-driven algorithms, summarized in Table 2:

*   **Linear Regression (LR):** Simple and used as a benchmark, but often **too basic to represent complicated relationships among variables**.
*   **Gaussian Process (GP):** Capable of capturing complicated, non-linear energy behavior, but its **computational and storage complexity increases** as the amount of training data increases.
*   **Support Vector Machine (SVM):** Performs well even with **small training data-sets**, but the **training time scales cubically** with the complexity of the data-set.
*   **Artificial Neural Networks (ANN):** Effective with non-linear time-series, but requires **vast volumes of training data** and suffers from **low interpretability** (black-box character), complicating debugging and refinement.

---

### Challenges and Limitations

#### I. Challenges and Limitations of Modeling Approaches

The paper sheds insight on the **limitations of each approach**.

##### A. Physical Modeling (White-Box Approaches)

Significant challenges exist in the practical application of physical modeling:

1.  **Extensive Data Requirement:** These tools require a variety of input data, such as **meteorological parameters, geometric and non-geometric parameters, and occupant behavior**, to generate a realistic simulation.
2.  **Data Accessibility:** These required parameters **may not be accessible to many institutions**.
3.  **Complexity for Large Structures:** For a huge structure, **getting information about each room or a part of a building is more challenging and requires much time**.
4.  **Inaccurate Simulation:** Due to the **absence of exact data, the simulation will be inaccurate**.
5.  **Validation and Calibration Delay:** These models can only be **validated and calibrated after the building has been completed**. This factor leads to a discrepancy between simulated and real energy consumption, which is a **significant drawback**.
6.  **Cost and Time:** Operating these simulation tools generally requires **time-consuming specialist effort, making it tough to complete in a cost-effective way**.

##### B. Data-Driven Modeling

While efficient and precise, data-driven models face key obstacles:

1.  **Dependence on Historical Data:** Data-driven models rely on the **availability of past data** to anticipate energy behavior.
2.  **Difficulty in Data Collection:** Building a database to develop the model is critical; however, **data privacy policies and commercial interests make data collection difficult**.
3.  **Reduced Quality of Findings:** Difficulty in data collection can **reduce the quality of the final findings**.
4.  **Gray-Box Complexity:** Fitting appropriate gray-box models for complex systems like buildings is **difficult** since the relationship between the many components and characteristics is usually unknown or too complicated to be clearly described.

#### II. Limitations of Data-Driven Algorithms

Each data-driven algorithm has specific limitations regarding complexity, data volume, and interpretation.

| Model | Limitations | Source Reference |
| :--- | :--- | :--- |
| **Linear Regression (LR)** | Simplicity is not always the best option when it comes to **capturing complicated relationships** among variables; might be **too basic**. | |
| **Gaussian Process (GP)** | One of the major drawbacks is that its **computational and storage complexity increases as the amount of training data increases**. | |
| **Support Vector Machine (SVM)** | The **training time of this approach scales cubically with the complexity of the data-set**. | |
| **Artificial Neural Network (ANN)** | Requires **vast volumes of training data**. It has **low model interpretability** (black-box character), which makes **debugging and model refinement much more difficult**. It is **prone to overfitting** and **time consuming to train**. | |

#### III. Challenges Related to Input Variables

The paper outlines limitations concerning the selection and management of input features:

1.  **Feature Selection Tradeoff:** **Insufficient input features reduce model accuracy**, while **too many repetitive input variables raise model computational burden and completion time**.
2.  **Weather Data Availability:** It is **hard to obtain all weather prediction factors** (such as dry-bulb temperature, wind speed, humidity ratio, and solar radiation), which is why researchers often use only one most prominent parameter (like dry bulb temperature) to avoid over-fitting and computational burden.

#### IV. Key Challenges in Modeling Occupant Behavior (OB)

Due to the unique characteristics of occupant behavior, researchers face three main key challenges while modeling and simulation:

1.  **Stochastics:** Occupant behavior **does not always repeat itself from day to day** due to a variety of factors.
2.  **Diversity:** Refers to the **diverse behaviors among occupants** that occur even when the surroundings are the same, due to **differences in tolerances and comfort choices**.
3.  **Complexity:** Tenant behavior is **multifaceted and impacted by a variety of disciplinary elements** (physical, physiological, psychological, contextual, and social).


---

## Missing and Gaps

You are requesting a concise summary of the **gaps and missing areas** identified in the RRL-02.pdf paper, along with corresponding **project opportunities**, ensuring that important details are retained.

## Missing or Gaps in Energy Baseline Prediction Research

The research gaps primarily concern the practical and theoretical limitations of current modeling approaches.

### 1. Data and Feature Engineering Gaps
*   **Data Scarcity and Quality:** Data-driven models rely heavily on **historical data**, but **data privacy policies and commercial interests make data collection difficult**, compromising the quality of findings.
*   **Input Feature Selection:** Researchers struggle with a tradeoff: **insufficient input features reduce model accuracy**, while **too many repetitive input variables raise model computational burden and completion time**.
*   **Incomplete Weather Data:** It is **hard to obtain all weather prediction factors**, which leads researchers to often use only one prominent parameter, potentially affecting accuracy while avoiding over-fitting.

### 2. Modeling Highly Complex Factors
*   **Occupant Behavior (OB) Complexity:** Modeling OB is fundamentally challenging due to its unique characteristics:
    *   **Stochastics:** Behavior **does not always repeat itself from day to day**.
    *   **Diversity:** Behavior varies among occupants due to differences in **tolerances and comfort choices**.
    *   **Complexity:** Behavior is **multifaceted and impacted by physiological, psychological, contextual, and social elements**.

### 3. Algorithmic Scalability and Interpretability
*   **Computational Limitations:** Highly accurate models like **Gaussian Processes (GP)** experience **increased computational and storage complexity as the amount of training data increases**. Similarly, **Support Vector Machine (SVM) training time scales cubically** with data-set complexity.
*   **ANN Black-Box Nature:** **Artificial Neural Networks (ANNs)** require **vast volumes of training data** and suffer from **low model interpretability**, which makes **debugging and refinement much more difficult**.
*   **Gray-Box Difficulty:** Fitting appropriate gray-box models is **difficult** because the relationship between building components is often unknown or too complicated.

### 4. Need for Standardization
*   **Tradeoff Guidance:** There is a need for standardized analysis that considers **tradeoffs between result accuracy, method complexity, and training period time**.
*   **Benchmarks:** Generating **M\&V benchmarks for energy efficiency rehabilitation** is necessary.


**Project Opportunity:** 
Project opportunities should target overcoming these gaps, focusing on practical implementation and robust modeling:

| Opportunity Area | Project Focus | Rationale (Addressing Gaps) |
| :--- | :--- | :--- |
| **Hybrid Model Innovation** | Develop **scalable, interpretable Hybrid Gray-Box/ML models** that optimize physics parameters using data-driven techniques. | Addresses the computational complexity of GP and SVM, and the low interpretability of ANNs, while retaining the benefits of physical laws. |
| **Smart Feature Engineering** | Research methods for **automated, robust input feature selection and transformation** (e.g., into concise degree-days) under data-scarce conditions. | Solves the tradeoff challenge (**accuracy vs. computational burden**) and mitigates issues arising from hard-to-obtain weather data and data privacy. |
| **Occupant Behavior Standardization**| Create a modular, standardized framework for **integrating complex Occupant Behavior (OB)**, accounting for stochastics, diversity, and complexity. | Provides tools to accurately incorporate the most challenging input variable (OB) and aids in establishing crucial **M\&V benchmarks**. |


## Existing softwares
- EnergyPlus
- BLAST
- DOE-2
- TRNSYS
- ESP-r