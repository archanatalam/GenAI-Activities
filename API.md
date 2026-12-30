class APITest:
    def __init__(self, test_id, endpoint, expected_status, actual_status):
        self.test_id = test_id
        self.endpoint = endpoint
        self.expected_status = expected_status
        self.actual_status = actual_status
    def run(self):
        if self.expected_status == self.actual_status:
            return "PASS"
        else:
            return "FAIL"
    def is_successful(self):
        return 200 <= self.actual_status <= 299
    def report(self):
        return f"{self.test_id} | {self.endpoint} | Expected: {self.expected_status} | Actual: {self.actual_status} | {self.run()}"
tests = [
    APITest("API01", "students", 200, 200),
    APITest("API02", "students/10", 200, 404),
    APITest("API03", "login", 401, 401),
    APITest("API04", "register", 201, 201)
]
for test in tests:
    print(test.report())
    print("Successful:", test.is_successful())
    print()
