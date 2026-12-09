# Example 1: Parts of a URL

print("Example 1: Parts of a URL")

from urllib.parse import urlparse, parse_qs
url = urlparse("http://localhost:8000/posts?limit=2")
print(url.scheme, url.hostname, url.port)
print(url.path)
print(parse_qs(url.query))

# Example 2:  Methods and inten

print("\nExample 2: Methods and intent")

operations = {"GET": "read", "POST": "create", "PUT": "replace/update", "DELETE": "remove"}
for method, intent in operations.items():
    print(method, intent)

# Example 3:  Status and body

print("\nExample 3: Status and body")

import json
status = 204
body = '{"id": "p1", "title": "Hello"}'
if 200 <= status < 300:
    post = json.loads(body)
    print(post["title"])
print(status == 204)


# Example 4:    Headers and origins

print("/nExample 4:  Headers and origins")

headers = {"Content-Type": "application/json"}
origin = "http://localhost:5173"
api_origin = "http://localhost:8000"
print(headers["Content-Type"])
print(origin == api_origin)

