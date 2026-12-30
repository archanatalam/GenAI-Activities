
class TestCase:
    def __init__(self, test_id, test_name, expected, actual):
        self.test_id = test_id
        self.test_name = test_name
        self.expected = expected
        self.actual = actual
    def run(self):
        if self.expected == self.actual:
            return "PASS"
        else:
            return "FAIL"
    def report(self):
        print(self.test_id, self.test_name, self.run())
tests = [
    TestCase("TC01", "Valid registration", "Success", "Success"),
    TestCase("TC02", "Invalid email", "Error", "Error"),
    TestCase("TC03", "Empty username", "Error", "Success"),
    TestCase("TC04", "Duplicate email", "Error", "Error"),
    TestCase("TC05", "Valid password", "Success", "Success")
]
pass_count = 0
fail_count = 0
for test in tests:
    test.report()
    if test.run() == "PASS":
        pass_count += 1
    else:
        fail_count += 1
print("Total PASS:", pass_count)
print("Total FAIL:", fail_count)
