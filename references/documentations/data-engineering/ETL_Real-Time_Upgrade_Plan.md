# ETL Real-Time Upgrade Plan

## 1. Summary & Problem Statement

This document outlines the findings from a review of the existing `hauska-revit-converter-backend` ETL process and defines the high-level requirements for building a new, real-time data ingestion pipeline to support the upcoming IoT pilot site.

**Problem:** The current ETL system is a **batch-processing pipeline** designed exclusively for the MVP. It can only ingest data from a local CSV file. It is not capable of handling a continuous stream of data from a real-time source like an IoT device API.

**Objective:** To design and build a new, scalable, real-time ETL pipeline that can ingest, process, and store sensor data from the pilot site as it is generated.

---

## 2. Evidence from the Current System

Our conclusion that the existing system is not real-time is based on evidence from both the application code and the infrastructure-as-code.

### Application Code (`hauska-revit-converter-backend`)

*   The data extraction logic is handled by a repository named **`in-csv.repository.ts`**. Its sole function is to read from a local CSV file.
*   There is no code in the ETL module that makes HTTP requests to an external API for data (e.g., no use of `HttpService` or `axios`).
*   The entire process is designed around a single data source designated as "Provider A", which is the static CSV file.

### Infrastructure (`hauska-revit-converter-cloudformation`)

*   The CloudFormation templates define an **asynchronous file-processing pipeline** using S3, SQS, and Lambda. This architecture is designed to react to *file uploads*, not a continuous data stream.
*   There are **no AWS resources defined** for real-time ingestion, such as:
    *   `AWS::ApiGateway` (to create an API endpoint for sensors to post data to).
    *   `AWS::Kinesis` (for real-time data streaming).
    *   An `AWS::IoT::TopicRule` (to route data from IoT Core).

---

## 3. High-Level Requirements for Real-Time Ingestion

To build a true real-time pipeline, the following components need to be designed and implemented:

1.  **API Gateway Endpoint:**
    *   A secure HTTP endpoint that IoT devices can send `POST` requests to.
    *   This will serve as the main entry point for all incoming real-time data.

2.  **Message Queue (SQS):**
    *   The API Gateway should not process the data directly. It should immediately place the raw sensor data into a Simple Queue Service (SQS) queue.
    *   This decouples ingestion from processing and makes the system resilient to spikes in traffic or downstream failures.

3.  **Processing Logic (Lambda Function):**
    *   An AWS Lambda function will be configured to trigger automatically for every new message that appears in the SQS queue.
    *   This function will contain the **Transform** and **Load** logic:
        *   **Transform:** It will parse the incoming data, validate it, and transform it into our standardized database schema.
        *   **Load:** It will connect to the RDS instance and write the transformed data into the `TimescaleDB` `measurements` hypertable.
