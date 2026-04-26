# parameters are inputs defined in the function definition.
# Arguments are the actual values passed to the function when it is called.
def greet(first_name, last_name):
    print(
        f"Hello! {first_name} {last_name} Welcome to the Python programming world.")


greet("John", "Doe")


def get_greeting(name):
    return f"Hi {name}"


print(get_greeting("Alice"))


# optional parameters comes last in the function definition and have default values.
# If the caller does not provide a value for an optional parameter, the default value is used.
def increment(number, by=1):
    return number + by


result = increment(5, by=2)
print(result)  # Output: 7


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print(multiply(2, 3, 4, 5))  # Output: Numbers to multiply: (2, 3, 4)
