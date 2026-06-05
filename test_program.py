import requests

BASE_URL = "http://localhost:5302"

def run_test(name, method, endpoint, payload=None, expected_status=None):
    print(f"\n--- {name} ---")
    try:
        if method == "POST":
            response = requests.post(f"{BASE_URL}{endpoint}", json=payload)
        else:
            response = requests.get(f"{BASE_URL}{endpoint}")

        print(f"Status:   {response.status_code}")
        print(f"Response: {response.json()}")

        if expected_status and response.status_code == expected_status:
            print("PASS")
        elif expected_status:
            print(f"FAIL (expected {expected_status})")
    except Exception as e:
        print(f"ERROR: {e}")


# Test 1: Single valid hex code
run_test(
    name="Test 1: Single valid hex code",
    method="POST",
    endpoint="/resolve",
    payload={"colors": ["#FF0000"]},
    expected_status=200
)

# Test 2: Batch of multiple hex codes
run_test(
    name="Test 2: Batch of multiple hex codes",
    method="POST",
    endpoint="/resolve",
    payload={"colors": ["#2C3E50", "#E74C3C", "#3498DB", "#2ECC71", "#F39C12"]},
    expected_status=200
)

# Test 3: Exactly 10 hex codes (batch limit)
run_test(
    name="Test 3: Exactly 10 hex codes (batch limit)",
    method="POST",
    endpoint="/resolve",
    payload={"colors": ["#FF0000", "#00FF00", "#0000FF", "#FFFF00", "#FF00FF",
                        "#00FFFF", "#FFFFFF", "#000000", "#808080", "#FFA500"]},
    expected_status=200
)

# Test 4: More than 10 hex codes
run_test(
    name="Test 4: More than 10 hex codes (limit exceeded)",
    method="POST",
    endpoint="/resolve",
    payload={"colors": [f"#FF{str(i).zfill(2)}00" for i in range(11)]},
    expected_status=400
)

# Test 5: Malformed hex code
run_test(
    name="Test 5: Malformed hex code (#ZZZZZZ)",
    method="POST",
    endpoint="/resolve",
    payload={"colors": ["#ZZZZZZ"]},
    expected_status=400
)

# Test 6: Missing 'colors' key
run_test(
    name="Test 6: Missing 'colors' key",
    method="POST",
    endpoint="/resolve",
    payload={"palette": ["#FF0000"]},
    expected_status=400
)

# Test 7: Health check
run_test(
    name="Test 7: Health check",
    method="GET",
    endpoint="/health",
    expected_status=200
)
