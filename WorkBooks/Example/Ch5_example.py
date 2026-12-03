## Example 1: Alist of titles
print("Example 1")

titles = ["Hello", "Learning"]
titles.append("Launch") ## Add a new title to the list
print(titles[0])
print(titles[1])
print(len(titles)) ## Returns the number of items in the list

### Example 2:  A post dictionary
print("")   
print("Example 2")

post = {"id": "p1", "title": "Hello"}
post["title"] = "Updated"
print(post["title"])
print(post.get("image_path")) ## Returns None if the key is not found
print("title" in post)  ## Returns True if the key is found

### Example 3:  Tuples and unique authors
print("")
print("Example 3")

dimensions = (640, 480)
width, height = dimensions
authors = {"Ada", "Lin", "Ada"}
print(width, height)
print(sorted(authors)) ## Returns a sorted list of the unique authors

### Example 4:   Copies and shared references
print("")
print("Example 4")

post = {"title": "Original"}
alias = post
copy = post.copy() ## Creates a shallow copy of the dictionary
alias["title"] = "Changed"
print(post["title"])
print(copy["title"])