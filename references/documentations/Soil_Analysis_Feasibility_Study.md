# Soil Analysis Feature: Feasibility Study and Output Options

**Date:** 2025-08-26
**Status:** Draft v4 (with Appendix)

## 1. Introduction

This document outlines a proposal to extend the Hauska BIM Cognitive Tool with soil analysis capabilities. The goal is to align with the strategic focus on eco-friendly, green builds and to enhance the platform's risk management features. The first step in this feasibility study is to define concrete, valuable outputs that can be presented to the client for feedback and prioritization.

This version includes a preliminary assessment of integration difficulty and a strategic recommendation to help guide the discussion.

## 2. Proposed Analysis Outputs

Below are four distinct analysis "reports" that the tool could generate. Each provides a different type of insight and has unique data, modeling, and integration requirements.

### 2.1. Predictive Settlement Report

*   **Question it Answers:** "How much is the ground expected to sink under the building's weight over time, and is there a risk of uneven settlement?"
*   **How it Works:** This model would use soil compressibility data and foundation loads to forecast settlement.
*   **Potential Output:**
    *   A 3D heatmap overlaid on the building's foundation plan, visualizing the predicted total settlement (e.g., in millimeters) for different parts of the structure over a 10, 20, or 50-year period.
    *   A graph showing the predicted rate of settlement over time.
*   **Preliminary Integration Difficulty:** `Hard`.
*   **Reasoning:** Requires complex geotechnical data (e.g., borehole logs, compressibility tests) which are often unstructured. The underlying physics-based models are computationally intensive and require introducing a new domain of scientific expertise to the project.

### 2.2. Bearing Capacity & Stability Assessment

*   **Question it Answers:** "Is the soil strong enough to support the building, or is there a risk of structural failure due to soil weakness?"
*   **How it Works:** This analysis calculates a "Factor of Safety" by comparing the soil's shear strength to the stress induced by the building's load.
*   **Potential Output:**
    *   A simple risk rating (e.g., `Low Risk`, `Medium Risk`, `High Risk`) for the entire foundation.
    *   A color-coded visualization of the foundation elements (footings, slabs) indicating the calculated Factor of Safety for each.
*   **Preliminary Integration Difficulty:** `Medium`.
*   **Reasoning:** While data requirements are similar to the settlement report, the analysis is typically a more straightforward, static calculation (a safety factor). It is less complex than a full time-series prediction model.

### 2.3. Stormwater Infiltration & Runoff Analysis

*   **Question it Answers:** "How will the site manage heavy rainfall? Where are the best locations for green infrastructure like rain gardens or permeable pavements?"
*   **How it Works:** This model simulates water infiltration based on soil permeability (hydraulic conductivity) and surface topography.
*   **Potential Output:**
    *   A site-level map showing predicted water flow paths and areas of high/low infiltration.
    *   A report quantifying the percentage of rainfall that becomes runoff vs. what is absorbed by the ground.
*   **Preliminary Integration Difficulty:** `Medium`.
*   **Reasoning:** Data like topography can be extracted from BIM models and basic soil type information may be more readily available. The modeling approach is scalable, from simple coefficients to more complex simulations, allowing for an easier entry point.

### 2.4. Geothermal Energy Suitability Report

*   **Question it Answers:** "Is the ground at this site suitable for installing a geothermal heat exchange system for efficient, eco-friendly heating and cooling?"
*   **How it Works:** This assessment would analyze the soil's thermal conductivity and ground temperature data.
*   **Potential Output:**
    *   A site map showing areas with the highest potential for geothermal exchange.
    *   A suitability score (e.g., `Poor`, `Fair`, `Good`, `Excellent`) with an estimated thermal capacity (in kW) to help size the HVAC system.
*   **Preliminary Integration Difficulty:** `Medium-Hard`.
*   **Reasoning:** The primary challenge is sourcing specialized data like soil thermal conductivity. The analysis itself is less complex than settlement, but the data is a significant dependency that may be difficult to acquire.

## 3. Strategic Recommendation

If asked for a recommendation, our suggestion is to prioritize the **Predictive Settlement Report**.

*   **Why:** It aligns most directly with the project's core mission of **early risk detection** and **predictive analytics**. It is a natural, powerful extension of our existing condensation risk feature, applying the same principles of long-term, data-driven forecasting to a new and critical domain (structural integrity). A durable, stable building is also fundamentally sustainable, strongly supporting the "green build" objective.

## 4. Next Steps

1.  **Client Feedback:** Present these options during the kick-off meeting to gauge interest and determine priorities.
2.  **Technical Deep Dive:** Based on the prioritized output, conduct a technical investigation into:
    *   Specific data sourcing and acquisition strategies.
    *   Selection of appropriate physics-based or machine learning models.
    *   Database schema modifications.
    *   Backend and API requirements.
    *   Revit visualization challenges.

## 5. Appendix: Preparatory Questions for Technical Deep Dive

This section contains a prepared list of questions to guide the technical deep dive once a feature has been prioritized by the client. We have focused on the 'Predictive Settlement Report' as the most likely candidate.

### 5.1. Data Sourcing & Format Questions

*(Goal: To understand the availability, format, and quality of the necessary geotechnical data)*

1.  **Source & Format:** In what format do you typically receive geotechnical reports from your survey partners (e.g., unstructured PDFs, paper documents, a specific software format like gINT, or raw CSV files)?
2.  **Data Granularity:** Do these reports usually contain the raw data from lab tests (like consolidation or triaxial shear tests), or only the summarized interpretations and recommendations from the engineer?
3.  **Accessibility:** Is historical borehole log data from past projects archived in a central, accessible location? Or is it stored on a project-by-project basis?
4.  **Process & Stakeholders:** When a new project begins, who is the person or team responsible for commissioning the geotechnical survey and owning the resulting report?
5.  **Data Custodianship:** Would it be possible to get a few anonymized examples of past geotechnical reports so we can understand the typical structure and data content?

### 5.2. UX & Visualization Questions

*(Goal: To understand what makes the output useful and actionable for the end-user)*

1.  **Primary User:** Who is the main person who would use this settlement analysis? A structural engineer, an architect, or a project manager? What is their primary goal?
2.  **Critical Decision:** What is the single most important decision this analysis would help them make? (e.g., choosing a foundation type, validating a design, planning long-term monitoring).
3.  **Level of Detail:** What is more important to see: a high-level visual heatmap of the entire foundation showing potential trouble spots, or a precise table of predicted settlement values for each structural column?
4.  **Interactivity:** How would the user want to interact with the results? Would they want to "scrub" a timeline to see settlement evolve from Year 1 to Year 30, or is a final "end-state" prediction sufficient?
5.  **Context:** What other information would be critical to show alongside the settlement prediction to make it trustworthy and useful? (e.g., locations of the original boreholes, the soil layers used in the model).
