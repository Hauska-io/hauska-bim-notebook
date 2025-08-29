# Telemetry Schema (IoT Data)

Historical Data Schema (all hypertables)

## Entities

### measurements
+ id: UUID
+ sensor_id: uuid
+ project_id: uuid
+ timestamp: timestamp
+ source: varchar

### sensor_measurements
+ id: UUID
+ measurement_id: bigint
+ timestamp: timestamp
+ metric: text
+ value: double precision
+ unit: varchar

## Relationships

```mermaid
erDiagram
    measurements ||--o{ sensor_measurements : "has_readings"
```
