# Public Datasets for Geotechnical Settlement Modeling and Soil Bearing Capacity Analysis

Predictive settlement and bearing capacity modeling in geotechnical engineering benefit from robust datasets containing in‑situ test results and soil properties. Below is a curated list of open-access, well-documented datasets — ranging from national geotechnical databases to international initiatives and research compilations — that provide Standard Penetration Test (SPT) blowcounts, Cone Penetration Test (CPT) data, borehole logs, and lab-derived soil parameters. Each entry notes the dataset source, key attributes, machine‑learning suitability, and access notes (including any licensing or format considerations).

---

## 1) National Geotechnical Databases (Authoritative Sources)

### **BGS National Geotechnical Properties Database (UK)**
- **Source:** British Geological Survey (BGS).
- **What’s inside:** Data compiled from tens of thousands of boreholes and site investigation reports, with extensive **lab test results** and **in‑situ measurements** (e.g., SPT N-values). Often imported via AGS files; stratigraphy and basic groundwater info commonly included.
- **ML suitability:** Very strong — large, structured, and diverse. Good for training models that infer soil parameters or support settlement/bearing capacity estimation.
- **Access & license:** Open Government Licence with attribution; some access via BGS portals and request-based services.

### **USGS NGGDPP & State Geotechnical Data (USA)**
- **Source:** U.S. Geological Survey’s National Geologic and Geophysical Data Preservation Program; state surveys and partners.
- **What’s inside:** **Borehole logs**, SPT/CPT where available, and associated geologic units. Several state-level compilations (e.g., Utah, California) provide thousands of SPT/CPT records suitable for liquefaction and settlement studies.
- **ML suitability:** Good — often machine‑readable (CSV, DIGGS/gINT exports). Coverage and detail vary by state.
- **Access & license:** Public domain (US government data) or open licenses; attribution recommended.

### **New Zealand Geotechnical Database (NZGD)**
- **Source:** NZGD consortium (established after the Canterbury earthquakes).
- **What’s inside:** Large national repository including **CPT**, **SPT**, borehole logs, lab tests, and groundwater readings; tens of thousands of traces and logs.
- **ML suitability:** Excellent — consistent formats and rich metadata; widely used in academic/industry modeling.
- **Access & license:** Open access with free registration and terms of use; encourages data contribution.

### **Japan MLIT / GSJ Borehole Data**
- **Source:** Ministry of Land, Infrastructure, Transport and Tourism (MLIT) and Geological Survey of Japan (AIST/GSJ).
- **What’s inside:** National and urban borehole datasets with **SPT N-values**, soil classification, and stratigraphy; standardized schemas for many regions.
- **ML suitability:** High — structured datasets (often shapefiles/XML) suitable for parsing and modeling.
- **Access & license:** Government open data; documentation primarily in Japanese.

---

## 2) International and Regional Open Data Initiatives

### **EU INSPIRE / European Geological Data**
- **Source:** National geological surveys under the INSPIRE directive.
- **What’s inside:** INSPIRE-compliant borehole/soil layers datasets (metadata, geometry, stratigraphy; SPT/CPT presence varies).
- **ML suitability:** Moderate to high — standardized schemas make cross-country ingestion feasible; depth of test data varies.
- **Access & license:** Typically **CC‑BY** or national open licenses (attribution).

### **Canadian Open Geotechnical Data**
- **Source:** Federal and provincial open data portals.
- **What’s inside:** Borehole locations, stratigraphy, permafrost boreholes (north), and some in‑situ/lab parameters depending on program.
- **ML suitability:** Moderate — machine‑readable formats (CSV/GIS) common; regional coverage.
- **Access & license:** Government Open License (attribution).

### **Global Soil/Geotechnical Parameter Compilations**
- **Examples:** Large regional soil property programs (e.g., pan‑EU soil surveys) and open packages that tabulate **cohesion**, **friction angle**, **porosity**, etc.
- **ML suitability:** Useful for **feature enrichment** and **priors** when local in‑situ data are sparse; beware testing-standard differences.
- **Access & license:** Generally open (CC‑BY or similar), with citation/attribution.

---

## 3) Curated Research Datasets for ML Applications

### **PERL Geotechnical Dataset (Italy)**
- **Source:** Open dataset from a peer‑reviewed study (Emilia‑Romagna region).
- **What’s inside:** ~1,800+ investigations spanning **CPT/CPTu**, **SPT**, boreholes/trenches, geophysics; tip resistance, sleeve friction, Vₛ, stratigraphy, and selected lab results.
- **ML suitability:** **High** — uniform formatting, GIS‑ready, and previously used for model training (e.g., liquefaction susceptibility, mapping).
- **Access & license:** Open (Creative Commons) via the journal’s data repository.

### **Taipei Basin In‑Situ Test Dataset (Taiwan)**
- **Source:** Data in Brief / Mendeley Data (open research dataset).
- **What’s inside:** Side‑by‑side **SPT**, **SCPT/CPT** (qₚ, fₛ, pore pressure), and **Vₛ** measurements at multiple Holocene sites; tabular format.
- **ML suitability:** High — clean CSV/spreadsheets; used for ML prediction of Vₛ from CPT/SPT features (transferable to geotech property inference).
- **Access & license:** Open license via repository link.

### **Literature‑Derived Soil Parameters (Global/Italy)**
- **Source:** Scientific Data / similar peer‑reviewed compilations.
- **What’s inside:** ~2–3k records of **effective cohesion**, **friction angle**, **porosity**, categorized by lithotype; used to assign typical parameters to geologic units.
- **ML suitability:** Very useful for **imputation** and **priors** in models (e.g., estimating φ or c when only soil type is known).
- **Access & license:** Open access; cite the source paper when used.

---

## 4) Suitability and Licensing Notes

- **Machine‑readable formats:** National databases and curated research datasets increasingly provide **CSV, shapefile, GeoJSON, DIGGS/gINT exports**, enabling rapid ingestion for ML pipelines.
- **Coverage vs. depth:** National repositories offer **breadth**, but **detail varies** (SPT common; CPT/lab parameters less ubiquitous). Research datasets tend to be **smaller but richer** and analysis‑ready.
- **Licensing:** Most government/academic datasets are **open or CC‑BY**. Always include attribution and review any terms (e.g., “no warranty,” contribution expectations).
- **FS and loads:** Public datasets **rarely include structural loads or as‑built FS**. Compute **bearing capacity (q_ult)** from soil data and obtain **applied loads (q_actual)** from BIM/structural models to derive **FS = q_ult / q_actual**.
- **Augmentation strategies:** Use **SPT↔φ**, **CPT qc↔φ/c**, and density correlations to infer missing parameters; complement with **regional geology layers** and **hydrogeologic data** (e.g., water table) to improve settlement/bearing capacity models.

---

## 5) Quick Guide: Best Uses in Hauska BIM

- **Training ML surrogates:** NZGD, BGS (selected exports), and PERL are strong bases for training **surrogate models** (e.g., estimating φ, c, or bearing capacity proxies) and **anomaly detection** on soil profiles.
- **Project bootstrapping:** When site‑specific data are absent, combine **INSPIRE/USGS boreholes** near the site with **literature‑derived parameters** to initialize soil profiles for early‑stage design.
- **Model validation:** Use curated research datasets (Taipei, PERL) to **benchmark** ML predictions of settlement‑relevant properties and to validate **feature importance** (e.g., D/B, B, φ dominance).

---

### Summary
Engineers and data scientists now have access to substantial open geotechnical data. While **structural loads and final FS** are not included publicly, the combination of **borehole/CPT/SPT** records with **literature‑derived parameters** provides a solid foundation for **predictive settlement** and **bearing capacity** modeling in BIM-integrated workflows.
