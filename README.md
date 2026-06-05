# Color Name Resolver Microservice

Converts hex color codes into human-readable color names in batches of up to 10.

---

## Setup

1. Install dependencies:
```
python -m pip install flask
```

2. Start the microservice:
```
python app.py
```

The service runs on **http://localhost:5302**

---

## Communication Contract

### Endpoint: `POST /resolve`

Resolve up to 10 hex codes into human-readable color names.

**Request format:**

```json
{
  "colors": ["#2C3E50", "#E74C3C", "#3498DB"]
}
```

**Example request (Python):**

```python
import requests

response = requests.post(
    "http://localhost:5302/resolve",
    json={"colors": ["#2C3E50", "#E74C3C", "#3498DB"]}
)
data = response.json()
print(data["names"])
# e.g. {"#2C3E50": "Midnight Navy", "#E74C3C": "Crimson", "#3498DB": "Cornflower Blue"}
```

**Success response (HTTP 200):**

```json
{
  "names": {
    "#2C3E50": "Midnight Navy",
    "#E74C3C": "Crimson",
    "#3498DB": "Cornflower Blue"
  }
}
```

**Error responses:**

| Scenario | Status | Response |
|---|---|---|
| Missing `colors` key | 400 | `{"error": "Request body must include a 'colors' key..."}` |
| Invalid hex code | 400 | `{"error": "Invalid hex code: '#ZZZZZZ'..."}` |
| More than 10 hex codes | 400 | `{"error": "Batch limit exceeded. Maximum of 10 hex codes per request"}` |
| Empty array | 400 | `{"error": "colors must be a non-empty array of hex codes"}` |

---

### Endpoint: `GET /health`

Returns `{"status": "ok"}` with HTTP 200 to confirm the service is running.

---

## Notes

- Hex codes must be in `#RRGGBB` format (6 digits, case-insensitive)
- Color names are resolved by finding the closest match from a named color library using Euclidean distance in RGB space
- Maximum of 10 hex codes per request
- The microservice runs in its own process and is called via HTTP — no direct function imports