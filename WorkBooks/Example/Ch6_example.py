## Example 1: Number each post.
print("Example 1: Number each post.")
titles = ["Hello", "Launch", "Goodbye", "Welcome", "Farewell"]
for number, title in enumerate(titles, start=1): ## Enumerate the titles to get their index and title
    print(f"{number}. {title}")
   

## Example 2: Filter and transform.
print("")
print("Example 2: Filter and transform.")
posts = [{"title": "Hello", "views": 20},
          {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts if p["views"] >= 10] ## Filter and transform the posts to get popular titles in uppercase
print(popular) 

### Example 3:  A bounded while loop.
print("")
print("Example 3: A bounded while loop.")

attempt = 0
while attempt < 3:
    attempt += 1
    print(f"Attempt {attempt}")

### Example 4: Totals and early exit.
print("")
print("Example 4: Totals and early exit.")

views = [3, 0, 7]
total = 0
for value in views:
    total += value ## Calculate the total number of views
print(total)
for value in views:
    if value == 0:
        print("Unviewed post found")
        break
