**Thermal Confort: Demo Feedback**

**Suggest improvements:**
- The current date range appears to be limited to 2019–2020. Moving forward, can we apply an expanded range across all simulations — including the current condensation simulation — so we can leverage our existing dataset while also enabling forward-looking predictions? Ideally, we’d like to extend this window to cover 2019–2030 (or beyond) to support future forecasting. Please implement this using the lowest-lift approach possible.

- The overall concept looks great — I really like how interactive the demo is and the range of simulation options available. The PDF report generation feature is a solid addition, and I’d love to see that included across all current and future simulations. One quick note: since these are simulation-based results, it might be good to include a short disclaimer at the bottom of each generated report — something along the lines of: ‘This report represents simulated data and should not be considered a substitute for a professional engineering or environmental assessment.’ That way, we ensure clarity and reduce any potential legal liability for Hauska. Also, if Michael has 10 minutes, I’d appreciate a quick in-person walkthrough so we can review it together.

**Note:**
- Noticing that the % Hours Within 80% PPD is returning 0% during simulation. Can you confirm if this is expected behavior or if our comfort threshold is being applied too strictly?

- Please also clarify the (<= value) * set 20 logic — from my understanding, this should represent the PPD ≤ 20% condition (i.e., 80% of occupants satisfied). Want to ensure that’s correctly reflected in the computation.

- Based on the current comfort simulations and existing data, how are we generating the predictions? Are they primarily derived from temperature, seasonal, and date-based inputs, or does the system also pull thermal properties directly from the Revit model (e.g., wall assemblies, ceiling types, glazing, insulation values, etc.) when the design is loaded? Understanding this will help us see how closely the simulation aligns with the actual building envelope and how far we can extend predictive accuracy for future modeling.

- In future simulation, how can we integrate "Future Feature Discussion: Geolocation"