## Example 1: Title length rules
print("Example 1")

title = "  Hello  ".strip() ## Removes leading and trailing whitespace
valid = 1 <= len(title) <= 3 ### Returns True if the title length is between 1 and 3 characters

if valid:
    print("Ready")
else:
    print("Check title")

## Example 2: Choose one status
print("")
print("Example 2")

views = 100
if views == 0:
    label = "New"
elif views < 100: ## Returns True if the views are less than 100
    label = "Growing"
else:
    label = "Popular"
print(label)

### Example 3: Ownership decision
print("")
print("Example 3")

signed_in = True
user_id = "user-a"
author_id = "user-b"
can_edit = signed_in or user_id == author_id
print(can_edit)
print(not signed_in) ## Returns True if the user is not signed in

### Example 4: Missing and empty values
print("")   
print("Example 4")

image_path = None
if image_path is None:
    print("No image")
title = None
if not title:
    print("Blank title")
print(image_path == title)