import json
# Create array of test cases
test_cases = [
    {
        "ID": "TC-001",
        "Title": "Verify login success",
        "Preconditions": "Chrome browser",
        "Steps": "Enter valid username and password, click login",
        "Expected Result": "Login successful"
    },
    {
        "ID": "TC-002",
        "Title": "Verify login with invalid password",
        "Preconditions": "Chrome browser",
        "Steps": "Enter valid username and invalid password, click login",
        "Expected Result": "Error message should be displayed"
    },
    {
        "ID": "TC-003",
        "Title": "Verify login with empty fields",
        "Preconditions": "Chrome browser",
        "Steps": "Leave username and password empty, click login",
        "Expected Result": "Validation message should be displayed"
    }
]

# Store data in JSON file
with open("test_cases.json", "w") as f:
    json.dump(test_cases, f, indent=2)
print("Data saved!")


# Load data from JSON file
with open("test_cases.json", "r") as f:
    loaded_data = json.load(f)

# Display loaded data
for tc in loaded_data:
    print("ID:", tc["ID"])
    print("Title:", tc["Title"])
    print("Preconditions:", tc["Preconditions"])
    print("Steps:", tc["Steps"])
    print("Expected Result:", tc["Expected Result"])
