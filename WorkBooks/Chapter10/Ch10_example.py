# Example 1: JSON round trip

print("\nExample 1: JSON round trip")
import json
post = {"title": "Hello", "image": None}
encoded = json.dumps(post)
decoded = json.loads(encoded)
print(encoded)
print(decoded == post)

# Example 2:  A temporary text file

print("\nExample 2: A temporary text file") 
from pathlib import Path
from tempfile import TemporaryDirectory 
with TemporaryDirectory() as folder: 
    path = Path(folder) / "draft.txt"
    with path.open("w", encoding="utf-8") as file:  
        file.write("Hello, JomCode")
    print(path.read_text(encoding="utf-8"))

# Example 3:  Configuration defaults

print("\nExample 3: Configuration defaults")

import os
origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
print(origin)
print(bool(os.getenv("SUPABASE_DB_URL")))

# Example 4:   Check the active interpreter

print("\nExample 4: Check the active interpreter")
import sys
from importlib.metadata import PackageNotFoundError, version
print(sys.executable)
try:
    print(version("fastapi"))
except PackageNotFoundError:
    print("FastAPI is not installed in this interpreter")

