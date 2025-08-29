# Interior / Exterior Temperature Decision Matrix

| **Term** | **Description** |
| --- | --- |
| **Interior sensor** | A sensor whose metadata flag **IsIndoor = true** |
| --- | --- |
| **Exterior sensor** | A sensor whose metadata flag **IsIndoor = false** |
| --- | --- |
| **Element sensors** | All sensors whose IDs appear in the element’s **linkedSensorIds** list sent by the client |
| --- | --- |
| **Exterior element** | Boolean flag **IsExteriorElement = true** (exterior walls, roofs, ceilings exposed to outdoor air) |
| --- | --- |
| **Partition element** | Boolean flag **IsExteriorElement = false** and both faces adjoin conditioned rooms (interior walls / ceilings) |
| --- | --- |
| **Ground-contact floor element** | Boolean flag **IsGroundFloor = true** (slab-on-grade or floor over soil) |
| --- | --- |

### **Decision Matrix**

| **Case** | **Sensor mix on element** | **Element Category** | **Inside conditions (**θ_i**)** | **Outside conditions (**θ_e**)** | **Comment** |
| --- | --- | --- | --- | --- | --- |
| **1\. Ground-contact floor** | Element has IsGroundFloor = true and at least one Interior sensor (exterior sensor optional) | Floors | Warmest Interior sensor | Inside temperature minus 6 °C | ISO §4.2.3 (b) ground-floor rule |
| --- | --- | --- | --- | --- | --- |
| **2\. Both interior & exterior sensors present** | At least one Interior **and** one Exterior sensor | Any | Warmest Interior sensor | Coldest Exterior sensor | Normal worst-case gradient |
| --- | --- | --- | --- | --- | --- |
| **3\. Two or more interior sensors, no exterior sensors** | Int count ≥ 2 and Ext count = 0 | Interior or exterior walls/ceilings | Warmest Interior sensor | Coldest Interior sensor (acts as outside) | Still yields a gradient using measured data |
| --- | --- | --- | --- | --- | --- |
| **4\. Single interior sensor, no exterior sensor** | Int count = 1 and Ext count = 0 | • If **IsExteriorElement = true** → exterior Wall, Roof, exterior ceiling, etc.<br><br>• If **IsExteriorElement = false** → interior partition wall/ceiling/floor | Warmest Interior sensor | • If IsExteriorElement = true → **Coldest exterior sensor in project**  <br>• If IsExteriorElement = false → **use the same temperature & RH as inside** | Exterior elements still need a temperature gradient; interior partitions have zero gradient → auto “Safe.” |
| --- | --- | --- | --- | --- | --- |
| **5\. Exterior sensors only, no interior sensor** | Int count = 0 and Ext count ≥ 1 | Any | Project indoor set-point (e.g., 20 °C, 50 % RH) | Coldest Exterior sensor | Design indoor values per ISO Annex A |
| --- | --- | --- | --- | --- | --- |
| **6\. No sensors at all** | Int count = 0 and Ext count = 0 | Any element | —   | —   | Skip simulation (insufficient data) |
| --- | --- | --- | --- | --- | --- |

All temperatures and RH values are assumed to be **monthly means** that the backend has already computed from raw sensor data.  

**Element flags to include for Revit Elements:**

- IsGroundFloor
- IsExteriorElement