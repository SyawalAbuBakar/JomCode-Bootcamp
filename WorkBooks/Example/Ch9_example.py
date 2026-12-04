### Example 1:  Handle a known conversion error

print("Example 1: Handle a known conversion error")

def parse_count(text): 
    try:
        return int(text)
    except ValueError:
        return None

print(parse_count("12"))
print(parse_count("twelve"))

### Example 2:  Raise a useful error

print("\nExample 2: Raise a useful error")

def clean_title(text):
    title = text.strip()
    if not title:
        raise ValueError("Title is required")
    return title

try:
    clean_title("   ")
except ValueError as error: 
    print(error)

### Example 3:  Boundary assertions

print("\nExample 3: Boundary assertions")

def allowed_size(size):
    return 0 < size <= 5 * 1024 * 1024

assert not allowed_size(0)
assert allowed_size(5 * 1024 *1024)
assert not allowed_size(5 * 1024 *1024 + 1)
print("3 checks passed")

### Example 4:  Inspect intermediate values

print("\nExample 4: Inspect intermediate values")

raw = "  Hello  "
cleaned = raw.strip()
print(repr(raw), len(raw))
print(repr(cleaned), len(cleaned))
assert len(cleaned) == 5
print("Example 4 passed")
