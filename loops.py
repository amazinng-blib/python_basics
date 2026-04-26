
# successful = True
# for number in range(3):
#     print("Attempted ",  number)
#     # print("Attempted ",  number, (number + 1) * ".")
#     if successful:
#         print("Successful")
#         break
# else:
#     print(f"Attempted {number + 1} times and failed")

# Nested loops

# for x in range(5):
#     for y in range(3):
#         print(f"({x}, {y})")


# print(type(5))
# comlex data type iterable object that generates numbers on demand (lazy evaluation)
# print(type(range(5)))

# string is also an iterable
# for x in "Python":
#     print(type(x))

# list is also an iterable
# for x in [1, 2, 3]:
#     print(x)

# for x in range(5):
#     print(type(x))


# while loops


# number = 100
# while number > 0:
#     print(number)
#     number //= 2

# command = ""
# while command.lower() != "quit":
#     command = input(">")
#     print("ECHO", command)

count = 0
for x in range(1, 10):
    if x % 2 == 0:
        print(x)
        count += 1
print(f"We have {count} even numbers")
