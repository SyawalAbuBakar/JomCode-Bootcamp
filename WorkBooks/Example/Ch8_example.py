### Example 1:  Import a standard module
print("Example 1: Import a standard module.")

from pathlib import Path ### Import the Path class from the pathlib module
path = Path("posts") / "draft.json"
print(path.name) ## Get the file name of the path
print(path.suffix) ## Get the file extension of the path (suffix built-in under path)

### Example 2:   A class and an instance
print("")
print("Example 2: A class and an instance.")

class Post:
    def __init__(self, title: str): ### Initialize the Post class with a title
        self.title = title.strip() ### Strip whitespace from the title

    def preview(self) -> str: ### Return the first 20 characters of the title
        return self.title[:20]

post = Post(" Hello world ")
print(post.preview())

### Example 3:   Annotations and optional values
print("")
print("Example 3: Annotations and optional values.")

def image_label(path: str | None) -> str: ### Define a function that takes an optional string path and returns a string label
    return "No image" if path is None else path ### Return "No image" if the path is None, otherwise return the path

print(image_label(None))
print(image_label("a/photo.png"))

### Example 4:    Qualified names and entry points
print("")
print("Example 4: Qualified names and entry points.")

import json
def main():
    print(json.dumps({"ok": True})) ### Print a JSON string representation of a dictionary with a key "ok" and value True

if __name__ == "__main__": ### Check if the script is being run directly
    main()