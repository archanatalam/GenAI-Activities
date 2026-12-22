#import req modules
import json

# Create data
test_cases = {
    "ID": "TC-001",
    "Title": "verify login success",
    "Preconditions": "Chrome browser",
    "Steps": "Open click - insert - check",
    "Expected Result": "login success"
}

# Store data in JSON file
with open("test_cases.json", "w") as f:
    json.dump(test_cases, f, indent=2)

print("Data saved!")

# Load data from JSON file
with open("test_cases.json", "r") as f:
    loaded_data = json.load(f)

# Display loaded data
print("ID:", loaded_data["ID"])
print("Title:", loaded_data["Title"])
print("Preconditions:", loaded_data["Preconditions"])
print("Steps:", loaded_data["Steps"])
print("Expected Result:", loaded_data["Expected Result"])