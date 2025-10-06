**Thermal Confort: Demo Feedback**

**Suggest improvements:**
- The current date range appears to be limited to 2019–2020. Moving forward, can we apply an expanded range across all simulations — including the current condensation simulation — so we can leverage our existing dataset while also enabling forward-looking predictions? Ideally, we’d like to extend this window to cover 2019–2030 (or beyond) to support future forecasting. Please implement this using the lowest-lift approach possible.

    * Current dataset is limited to 2019–2020 (static Kaggle source, chosen for MVP validation).
    * We can make a low-lift enhancement to expand the backend to accept extended windows (e.g., 2019–2030).

- The overall concept looks great — I really like how interactive the demo is and the range of simulation options available. The PDF report generation feature is a solid addition, and I’d love to see that included across all current and future simulations. One quick note: since these are simulation-based results, it might be good to include a short disclaimer at the bottom of each generated report — something along the lines of: ‘This report represents simulated data and should not be considered a substitute for a professional engineering or environmental assessment.’ That way, we ensure clarity and reduce any potential legal liability for Hauska. Also, if Michael has 10 minutes, I’d appreciate a quick in-person walkthrough so we can review it together.

    * Agreed — PDF generation is a valuable feature and we will standardize it all simulations (condensation, thermal comfort, and future ones).
    * We will include a short disclaimer at the bottom of each report:
    _"This report represents simulated data and should not be considered a substitute for a professional engineering or environmental assessment."_
    * This ensures clarity for users and reduces potential legal risk.

**Note:**
- Noticing that the % Hours Within 80% PPD is returning 0% during simulation. Can you confirm if this is expected behavior or if our comfort threshold is being applied too strictly?

    **This is expected behavior, not a calculation error. The 0% result indicates significant thermal comfort problems in the building.**

    **What's happening:**
    - **PPD values**: 40-90% (very high = poor comfort conditions)
    - **Threshold**: ≤20% PPD for 80% acceptability (ASHRAE 55-2023 standard)
    - **Result**: 0% of hours meet comfort standards

    **Why this is happening:**
    - **Temperatures**: 18-22°C (too cold for office comfort)
    - **PMV values**: -1.4 to -2.4 (cool to cold conditions)
    - **Expected PMV**: Should be close to 0 for optimal comfort

    **When users see 0%, they should:**
    - **Verify data quality**: Check sensor locations and HVAC system operation
    - **Investigate building performance**: Insufficient heating, poor insulation, or system issues
    - **Consider analysis adjustments**: Relax threshold to 30% PPD for more realistic results

    **Bottom line:** This 0% result provides valuable insights for building performance optimization and should be addressed as a real building issue, not a calculation problem.

- Please also clarify the (<= value) * set 20 logic — from my understanding, this should represent the PPD ≤ 20% condition (i.e., 80% of occupants satisfied). Want to ensure that’s correctly reflected in the computation.

    * You are correct — the logic `(≤ value) * set 20` represents the **PPD ≤ 20% condition**, which corresponds to **80% of occupants satisfied** (ISO 7730 standard).
    * This is the definition we are currently applying in the computation.
    * We will make sure the labeling in the code, reports, and UI clearly reflects this condition to avoid any ambiguity.


- Based on the current comfort simulations and existing data, how are we generating the predictions? Are they primarily derived from temperature, seasonal, and date-based inputs, or does the system also pull thermal properties directly from the Revit model (e.g., wall assemblies, ceiling types, glazing, insulation values, etc.) when the design is loaded? Understanding this will help us see how closely the simulation aligns with the actual building envelope and how far we can extend predictive accuracy for future modeling.

    **Currently, our thermal comfort simulations are based on environmental sensor data (temperature, humidity, air speed) rather than Revit model properties.**

    **Current Approach:**
    - **Primary inputs**: Temperature, humidity, air speed from IoT sensors
    - **Assumptions**: Standard clothing (0.5 clo), metabolic rates (1.0 met), MRT ≈ air temperature
    - **Data source**: Static House Temperature Dataset (2019-2020) for MVP validation

    **Future Roadmap:**
    - **Current**: Sensor-based thermal comfort analysis
    - **Future**: Machine learning model integration with Revit model properties for enhanced accuracy:
        - Wall assemblies and insulation values
        - Glazing properties and U-values
        - Ceiling types and thermal mass
        - HVAC system parameters

## **Deliverables Summary**

### **Bullet Point 1: Date Range Extension (2019-2030)**

**Deliverables Needed:**
- [ ] **Backend schema updates** to support extended date ranges, coordinate with Jeremiah
- [ ] **Testing** with extended date ranges
- [x] **Prototype** edit the date range

### **Bullet Point 2: PDF Generation & Disclaimer**

**Deliverables Needed:**
- [x] **Implement disclaimer** in all simulations and PDF reports
- [x] **Standardize PDF generation** across all simulation types
- [x] **Update report templates** with disclaimer

### **Bullet Point 3: 0% PPD Issue**

**Deliverables Needed:**
- [x] **Document the 0% behavior** in user documentation
- [x] **Add user guidance** for interpreting 0% results

### **Bullet Point 4: PPD ≤ 20% Logic Clarification**

**Deliverables Needed:**
- [x] **Update UI labels** to clearly show "PPD ≤ 20% (80% satisfied)"
- [x] **Update code comments** for clarity
- [x] **Update report documentation** with clear definitions