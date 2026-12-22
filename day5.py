results = ["pass", "fail", "pass", "blocked","PASS"]
passed = 0
for r in results:
    if r.lower() == "pass":
        passed += 1
print("Total test cases:", len(results))
print("Passed test cases:", passed)
for i ,r in enumerate(results):
    print(f"Test case {i+1}: {r}")




print numbers from 1 to 10 with range
for i in range(1,11):
    print(i,end=" ")


#loop over ["PASS","FAIL","PASS"] and print the pass count
# results = ["PASS","FAIL","PASS"]
# passed = sum(1 for r in results if r == "PASS")
# print(" how many times Pass will be counted:", passed)

#loop over ages 17,18,60,61 and print valid or invalid for the 18-60 rule


# ages=[17,18,60,61]
# for age in ages:
#     if 18<= age<=60:
#         print(f"Age {age}: Valid")
#     else:
#         print(f"Age {age}: Invalid")



#from a list of bug dicts a list of IDS  with priority "high" using list comprehension
bugs = [{"id": 1, "priority": "high"}, {"id": 2, "priority": "medium"},
    {"id": 3, "priority": "high"}, {"id": 4, "priority": "low"}
]





#simulate 10 chatbot runs as a list of true /False.priint the accuracy percentage
chatbot_results = [True, False, True, True, False, True, False, True, True, False]
accuracy = sum(chatbot_results) / len(chatbot_results) * 100
print(f"Chatbot Accuracy: {accuracy:.2f}%")