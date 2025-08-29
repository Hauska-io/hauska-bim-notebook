# Iot Data Flow

## Entities

### User

### Project saved

### ETL

### Stores in Timescale Cloud

## Relationships

```mermaid
erDiagram
    User --Creates a project--> Project saved --Triggers--> ETL --Transform data from mock Iot data from CVS--> Stores in Timescale Cloud
```