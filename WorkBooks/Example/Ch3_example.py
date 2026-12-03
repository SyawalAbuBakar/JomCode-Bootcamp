## Example 1: Post Field types.

title = "Hello"
views = 12
published = True
image_path = None
print("")
print("Example 1")
print(type(title).__name__)
print(type(views).__name__)
print(type(published).__name__)
print(type(image_path).__name__)

## Example 2: Size and precedence.

size_bytes = 1_500_000
size_mb = size_bytes / 1_000_000

print("")
print("Example 2")
print(size_mb)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(23 // 5 , 23 % 5)

## Example 3: Clean and preview text.

title = " My Story "
clean_title = title.strip() ## Removes leading and trailing whitespace

print("")
print("Example 3")
print(clean_title)
print(clean_title[:5]) ## Returns the first 5 characters of the string
print("Go"[:5])
print(f"{clean_title}: {len(clean_title)} characters") ## Returns the number of characters in the string

## Example 4: Known-valid input conversion.

first = "12"
second = "8"

print("")
print("Example 4")
print(first + second)
total = int(first) + int(second)
print(total)
print(f"{total} posts published") ## Returns the number of posts published