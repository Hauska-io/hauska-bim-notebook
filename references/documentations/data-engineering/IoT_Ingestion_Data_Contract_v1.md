# IoT Ingestion Data Contract v1

## 1. Objective
This document defines the official data contract for real-time sensor data sent from IoT devices at pilot sites to the Hauska BIM backend. All device firmware should adhere to this specification.

## 2. API Endpoint Details
*   **URL:** `[To Be Determined - e.g., https://api.hauska.com/v1/ingest]`
*   **HTTP Method:** `POST`
*   **Content-Type:** `application/json`

## 3. Authentication
*   **Method:** API Key
*   **Details:** A valid API key must be included in the request headers.
    *   **Header Name:** `X-API-Key`
    *   **Value:** `[To Be Provided]`

## 4. JSON Payload Schema
The body of the POST request must be a JSON object with the following structure.

| Field         | Type      | Required | Description                                                                              |
|---------------|-----------|----------|------------------------------------------------------------------------------------------|
| `sensorId`    | `string`  | Yes      | The unique identifier (UUID) of the sensor sending the data.                               |
| `timestamp`   | `string`  | Yes      | The UTC timestamp of the measurement in **ISO 8601 format** (e.g., `2025-08-22T14:30:00Z`). |
| `measurements`| `object`  | Yes      | An object containing one or more key-value pairs of measurements.                        |
| `metadata`    | `object`  | No       | An optional object for any other relevant metadata (e.g., firmware version, battery level). |

### 4.1 Measurements Object
The `measurements` object contains the actual sensor readings. Keys should be standardized.

| Key           | Type      | Unit      | Description                               |
|---------------|-----------|-----------|-------------------------------------------|
| `temperature` | `number`  | `Celsius` | The ambient air temperature.              |
| `humidity`    | `number`  | `%RH`     | The relative humidity percentage.         |
| `pressure`    | `number`  | `hPa`     | The atmospheric pressure. (Optional)      |
| `co2`         | `number`  | `ppm`     | The CO2 concentration. (Optional)         |


## 5. Example Payload
```json
{
  "sensorId": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
  "timestamp": "2025-08-22T14:30:00Z",
  "measurements": {
    "temperature": 22.5,
    "humidity": 45.2
  },
  "metadata": {
    "firmwareVersion": "1.2.3"
  }
}
```

## 6. Server Responses
*   **Success:**
    *   **Status Code:** `202 Accepted`
    *   **Body:** Empty. The data has been accepted for asynchronous processing.
*   **Authentication Error:**
    *   **Status Code:** `401 Unauthorized`
*   **Validation Error (Bad Payload):**
    *   **Status Code:** `400 Bad Request`
