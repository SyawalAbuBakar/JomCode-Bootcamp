### Example 1: A reusable preview

from turtle import title


print("Example 1: A reusable preview.")

def preview(text, limit=5):
    return text.strip()[:limit]

print(preview(" Hello world "))
print(preview(" Hello world ", limit=10))

### Example 2: Return several results.
print("")
print("Example 2: Return several results.")

def clean_fields(title, body):
    return title.strip(), body.strip()

title, body = clean_fields(" Hi World ", " Welcome ")
print(title)
print(body)

### Example 3: Local scope.
print("")
print("Example 3: Local scope.")

title = "Outside"
def label():
    title = "Inside"
    return title
print(label())
print(title)

### Example 4: Guard clauses.
print("")
print("Example 4: Guard clauses.")

def can_edit(user_id, author_id):
    if user_id is None:
        return False
    return user_id == author_id

print(can_edit(None, "a"))
print(can_edit("a", "a"))