class bug:
    def __init__(self, bug_id, summary, severity):
        self.bug_id=bug_id
        self.summary=summary
        self.severity=severity
        self.status="open"
    def display(self):
        print(self.bug_id,"|", self.summary, " |", self.severity," |", self.status)
    def close(self):
        self.status="closed"
bug1=bug("bug101", "login button not working", "high")
bug2=bug("bug102", "incorrect page title", "low")
bug3=bug("bug103", "Payment failure", "critical")
bugs=[bug1,bug2,bug3]
print("Bugs info")
for bu in bugs:
    bu.display()
bug2.close()
print("After closing bug")
bug2.display()

