# num1=int(input("Enter first number1: "))
# num2=int(input("Enter second number2: "))
# num3=int(input("Enter third number3: "))
# sum=num1+num2+num3
# sub=num1-num2-num3
# div=num1/num2/num3
# print("The sum of three numbers is:",sum)
# print(f"Sum of {num1},{num2},{num3} is {sum}")
# print("The subtraction of three numbers is:",sub)
# print("The division of three numbers is:",div)
# print(f"sub of {num1},{num2},{num3} is {sub}")
# print(f"div of {num1},{num2},{num3} is {div}")

# Conditional statements:

# if num1==num2 and num1==num3:
#     print("All numbers are equal")
# elif num1>num2 and num1>num3:
#     print(f"{num1} is the largest number")
# elif num2>num1 and num2>num3:
#     print(f"{num2} is the largest number")
# else:
#     print(f"{num3} is the largest number")
                #OR
# choice=input("Enter your choice + for addition, - for subtraction, / for division: ")
# if choice== "+":
#     sum=num1+num2+num3
#     print(f"Sum of {num1},{num2},{num3} is {sum}")
# elif choice== "-":
#     sub=num1-num2-num3
#     print(f"sub of {num1},{num2},{num3} is {sub}")
# elif choice== "/":
#     div=num1/num2/num3
#     print(f"div of {num1},{num2},{num3} is {div}")
# else:
#     print("Invalid choice")



# # or Opearations:
# if num1>num2 or num1>num3:
#     print(f"{num1} is the largest number")

# write the series from the n1 to n2 using for loop
# for n in range(num1,num2+1 ):
#     print(n,end=" ,")
# if i want the output in single line then we can use end=" " in print statement


# tid="TC_LOGIN_007"
# print(tid[0:2]) 
# print(tid[3:8]) 
# print(tid[-3:]) 
# print(tid[::-1])  


# results = ["pass", "fail", "pass", "fail"]
# results.append("fail")
# print("Total test cases:", len(results))
# print("Failed test cases:", results.count("fail"))
# print("Results:", results)
# parts = "TC_LOGIN_007".split("_")
# print("Split result:", parts)
# env = ("staging", "Chrome", 120)
# print("Environment:", env)
# env_list = ["staging", "Chrome", 120]
# env_list[0] = "production"
# print("Updated environment:",env_list)
# 1)
# cart_total = "Cart Total wrong "
# print("Original:",cart_total)
# print("Trimmed:",cart_total.strip())
# print("Uppercase:",cart_total.strip().upper())

# 2)
# year = "BUG-2026-0457".split("-")[1]
# number = "BUG-2026-0457".split("-")[2]
# print("Year:", year)
# print("Number:", number)



# 3)
results = ["p", "f", "p", "f", "p", "p"]
p = results.count("p")
total = len(results)
percentage = (p / total) * 100
print(f"Number of p tests: {p}")
print(f"P percentage: {percentage:.2f}%")
