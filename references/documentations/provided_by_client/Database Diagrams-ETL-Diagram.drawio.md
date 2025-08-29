# Projects Schema

## Entities

### materials
+ id: bigint PK
+ material_properties: jsonb  
+ metadata: jsonb
+ created_at: timestamp       
+ updated_at: timestamp

### materials_revit_elements
+ material_id: uuid FK        
+ revit_element_id: uuid FK

### revit_elements
+ id: uuid PK
+ element_id: uuid
+ category: enum
+ material_id: uuid
+ metada: jsonb
+ created_at: timestamp
+ updated_at: timestamp

### revit_elements_sensors
+ revit_element_id: uuid FK
+ sensor_id: uuid FK

### files
+ id: uuid PK
+ original_name: varchar
+ extension: varchar
+ cid: varchar
+ project_id: uuid FK
+ raw_response: jsonb
+ ipfs_raw_response: jsonb
+ created_at: timestamp
+ updated_at: timestamp

### data_providers
+ id: uuid PK
+ name: varchar
+ created_at: timestamp
+ updated_at: timestamp

### projects
+ id: uuid PK
+ name: varchar
+ address: varchar
+ simulation: boolean
+ project_parent_id: bigint
+ data_provider_id: uuid FK
+ created_at: timestamp
+ updated_at: timestamp

### sensors
+ id: uuid PK
+ meta_data: jsonb
+ magnitude: varchar
+ units_measurement: enum[]
+ project_id: bigint FK
+ location: jsonb
+ created_at: timestamp
+ updated_at: timestamp

### location
+ name: varchar
+ latitude: double precision
+ longitude: double precision
+ attitude: numeric(6.2)

## Relationships

```mermaid
erDiagram
    data_providers ||--o{ projects : "provides"
    projects ||--o{ files : "has"
    projects ||--o{ sensors : "monitors"
    materials ||--o{ materials_revit_elements : "used_in"
    revit_elements ||--o{ materials_revit_elements : "has_material"
    revit_elements ||--o{ revit_elements_sensors : "has_sensor"
    sensors ||--o{ revit_elements_sensors : "monitors_element"
```
*Note: The 'location' field in the 'sensors' entity is stored as JSONB and does not represent a direct relational foreign key to the 'location' entity. It's a denormalized or embedded data structure.*
