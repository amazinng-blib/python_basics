# and
# or
# not

high_income = False
good_credit = True
student = True
# if high_income and good_credit:
#     print("Eligible for loan")
# else:
#     print("Not Eligible for loan")

message = "Eligible for loan" if high_income or good_credit else "Not Eligible for loan"
# print(message)


# if not student:
#     print("Eligible")
# else:
#     print("Not Eligible")

message = "Eligible" if not student else "Not Eligible"
# print(message)


# chaning comparison operators

age = 17
# if age >= 22 and age < 65:
#     print("Eligible")
if 18 <= age < 65:
    print("Eligible")
else:
    print("Not Eligible")
