from functions.get_file_content import get_file_content

chars = get_file_content("calculator", "lorem.txt")
last_chars = chars[-60:]
print(last_chars)
print(get_file_content("calculator", "main.py"))

print(get_file_content("calculator", "pkg/calculator.py"))

print(get_file_content("calculator", "/bin/cat"))

print(get_file_content("calculator", "pkg/does_not_exist.py"))