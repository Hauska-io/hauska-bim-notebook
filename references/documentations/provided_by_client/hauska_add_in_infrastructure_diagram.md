# Hauska BIM – Infrastructure Diagram


```mermaid
flowchart LR

    subgraph Ingress
        ACM["AWS Certificate Manager"] --> ALB["Application Load Balancer (HTTPS)"]
        CloudFormation["AWS CloudFormation"]
        CloudWatch["Amazon CloudWatch"]
    end

    subgraph Compute
        ALB --> ECS["ECS Cluster (NestJS on Fargate)"]
    end

    subgraph File_Storage
        S3["S3 Bucket (Raw Files)"] --> SQS["IPFS Objects Queue (SQS)"]
        SQS --> Lambda["AWS Lambda (IPFS Publisher)"]
        Lambda --> IPFS["IPFS Network (via Fula)"]
        Lambda --> Postgres["PostgreSQL (Metadata)"]
    end

    subgraph Data_Persistence
        ECS --> Timescale["TimescaleDB (Sensor Telemetry)"]
        ECS --> Postgres
    end

    %% Monitoring
    ECS --> CloudWatch
    Lambda --> CloudWatch
    S3 --> CloudWatch

    %% Labels
    classDef ingress fill:#eef,stroke:#333,stroke-width:1px;
    classDef compute fill:#ffe,stroke:#333,stroke-width:1px;
    classDef storage fill:#efe,stroke:#333,stroke-width:1px;
    classDef data fill:#fef,stroke:#333,stroke-width:1px;

    class ACM,ALB,CloudFormation,CloudWatch ingress
    class ECS compute
    class S3,SQS,Lambda,IPFS storage
    class Postgres,Timescale data
