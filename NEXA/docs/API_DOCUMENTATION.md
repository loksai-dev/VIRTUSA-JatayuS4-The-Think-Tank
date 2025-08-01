# API Documentation

> Note: Each backend service exposes its own REST API. Below is a template for documenting endpoints. Please refer to the respective service documentation for full details.

## Example: Meeting Summarizer Service

### 1. Get Meeting Summary
- **URL:** `/api/meeting/summary`
- **Method:** `POST`
- **Request Payload:**
```json
{
  "transcript": "string"
}
```
- **Response Payload:**
```json
{
  "summary": "string",
  "key_points": ["string"]
}
```
- **Example:**
```js
fetch('/api/meeting/summary', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ transcript: "..." })
})
.then(res => res.json())
.then(data => console.log(data.summary));
```

## Example: NFR Platform Service

### 1. Get NFRs
- **URL:** `/api/nfr/list`
- **Method:** `GET`
- **Response Payload:**
```json
{
  "nfrs": [
    { "id": "string", "description": "string" }
  ]
}
```

## Example: Payload Generator Service

### 1. Generate Payload
- **URL:** `/api/payload/generate`
- **Method:** `POST`
- **Request Payload:**
```json
{
  "input": "string"
}
```
- **Response Payload:**
```json
{
  "payload": "string"
}
```

## Example: Search Retrieval Service

### 1. Search
- **URL:** `/api/search`
- **Method:** `POST`
- **Request Payload:**
```json
{
  "query": "string"
}
```
- **Response Payload:**
```json
{
  "results": ["string"]
}
```

---

> For more details, see the documentation in each backend service repository.
