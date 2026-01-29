from functions.write_file import write_file


print(f"\nResult for lorem.txt file:")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print("\nResult for pkg/morelorem.txt file:")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print("\nResult for /tmp/temp.txt file:")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))