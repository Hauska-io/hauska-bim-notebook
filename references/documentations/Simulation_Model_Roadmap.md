# Simulation Model: Known Limitations and Prioritized Roadmap

## 1. Overview

This document outlines the known limitations of the current Surface Condensation Risk simulation (as of Beta v1.0) and provides a prioritized roadmap for addressing them. The priority of each item is assessed based on its impact on the core project goals: **early risk detection** and **long-term traceability**.     

This roadmap can be used to inform sprint planning and create user stories for future development cycles.


## 2. Prioritization Framework

-   **High Priority:** Directly impacts a core value proposition (traceability,  
      reliability) or addresses a significant gap in the simulation's real-world       
      accuracy.
-   **Medium Priority:** A logical evolution of the feature that adds significant
      analytical depth and moves toward a more predictive model.
-   **Lower Priority:** A complex feature expansion that, while valuable, is less
      critical to solving the immediate user problem defined in the MVP/Beta.

---

## 3. Roadmap and Detailed Breakdown

### High Priority Items

These should be the primary focus for the next development cycle.

| Limitation | Impact on Core Goals | Recommendation |
| :--- | :--- | :--- |
| **No Simulation History or Replay** | This is the most critical issue, directly undermining the goal of **"long-term traceability."** Without a persistent record, it's impossible to compare results over time or audit past analyses. | Implement a `simulations` table in the database to store the parameters and results of each run. Add a "Replay" feature to the UI. |
| **Exclusion of High-Risk Zones (Corners, etc.)** | This significantly reduces the simulation's practical value for **"early risk detection,"** as it ignores the most common points of building failure. | Update the simulation logic to incorporate the ISO 13788 recommendation for handling these zones, likely by applying an increased internal surface resistance factor (`R_si`). |

### Medium Priority Items

These are powerful enhancements for evolving the product's analytical capabilities.

| Limitation | Impact on Core Goals | Recommendation |
| :--- | :--- | :--- |
| **Snapshot (Month-by-Month) Analysis** | The current model identifies risk but doesn't quantify its duration or severity over time, limiting its use for **"predictive maintenance."** | Evolve the model to support a cumulative "mould-index" or "time-of-exposure" calculation. This provides a more nuanced view of long-term risk. |

### Lower Priority Items (Future Enhancements)

This represents a significant expansion of scope and can be addressed in a later  phase.

| Limitation | Impact on Core Goals | Recommendation |
| :--- | :--- | :--- |
| **No Interstitial Condensation Analysis** | This is a different and more complex type of analysis. The current focus on surface condensation solves the most common and visible user problem first. | Defer this until the surface condensation model is fully mature, including the high-priority items listed above. |