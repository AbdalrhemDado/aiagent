from functions.run_python_file import run_python_file


print("1. Run calculator main with no args:")
print(run_python_file("calculator", "main.py"))
print()

print("2. Run calculator main with args:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print()

print("3. Run calculator tests:")
print(run_python_file("calculator", "tests.py"))
print()

print("4. Try outside working directory:")
print(run_python_file("calculator", "../main.py"))
print()

print("5. Try nonexistent file:")
print(run_python_file("calculator", "nonexistent.py"))
print()

print("6. Try non-python file:")
print(run_python_file("calculator", "lorem.txt"))
