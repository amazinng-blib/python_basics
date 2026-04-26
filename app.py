print('hello world')
print("*" * 10)

# pep8
# pip install autopep8 ---  for code formatting
# linter is a tool that checks for syntax errors and style issues in code

x = 1
y = 2
unit_price = 3


# data types
# primitives: int, float, str, bool
# non-primitives: list, tuple, set, dict

rating = 4.5
name = "John Doe"
is_published = True
students_count = 1000
print(students_count)
print(type(rating))
print(type(name))
print(type(is_published))

message = """
Hello, this is a multi-line string.
It can span multiple lines."""
print(message)


# function

# course = 'Python "Programming"'
course = "Python \"Programming"

print(len(course))  # function that returns the length of a string

print(course[-3:])
print(course)

first_name = "John"
last_name = "Doe"
# full_name = f"{first_name} {last_name}"
full_name = first_name + " " + last_name
full_name_len = f"{len(full_name)} {2 + 2}"
print(full_name_len)
