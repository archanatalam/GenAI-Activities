
# # tc={"id": "TC-LOGIN-02, "expected ": "Incorrect password", "proiority" :1}
# # print(tc["id"])
# # tc["status"]="PASS"
# # print(tc.keys())
# # print(tc.get("owner",unassigned"))
# # planned ={"TC-01","TC-02","TC-03","TC-04"}
# # executed ={"TC-01","TC-02","TC-03"}
# # print(executed)
# # print(planned-executed)
# # print(len(executed)/len(planned))
# # make a dict fo one of year test cases with 5 keysn and print each value 
# tc={
#     "id": "TC-LOGIN-02",
#     "expected": "Incorrect password",
#     "priority": 1,
#     "status": "PASS",
#     "owner": "unassigned"

# }
# for value in tc.values():
#     print(value)
# # add a status  "key" then print the dictionary
# tc["status"] = "FAIL"
# # print(tc)
# # # given 2 sets of test ids , print which were planned but not executed

# # tc={"TC-01","TC-02","TC-03","TC-04"}
# # planned ={"TC-01","TC-02","TC-03","TC-04"}
# # executed ={"TC-01","TC-02","TC-03"}
# # print(planned-executed)

# # # ask for age and print above for the 18-60 rule
# # age=int(input("Enter your age:"))
# # if age>=18 and age<=60:
# #     print("Eligible for vaccination")
# # else:
# #     print("Not eligible for vaccination")

# # store 3 test cases as a list of dictionaries ,print ids the ones with priority 1

# test_cases = [{"id": "TC-01", "priority": 1}, {"id": "TC-02", "priority": 2}, {"id": "TC-03", "priority": 1}
# ]
# for tc in test_cases:
#     if tc["priority"] == 1:
#         print(tc["id"])
# UserID=input("Enter your UserID:")
# password=input("Enter your password:")
# if UserID== "admin" and password == "admin123":
#     print("Login")
# else:
#     print("Invalid")
