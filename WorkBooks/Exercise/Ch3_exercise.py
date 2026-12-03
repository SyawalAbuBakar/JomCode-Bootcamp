## exercise 1: Post summary.
print("Exercise 1")

title = " Go   "
clean_title = title.strip() ## Removes leading and trailing whitespace
views = "12"
published = "8"
mising_image = None
print(clean_title)
print(clean_title[:5]) ## Returns the first 5 characters of the string
total = int(views) + int(published)
print(f"{total} views")
print(f"Missing image: {mising_image}")

### exercise 2: File-size report.
print("")
print("Exercise 2")

title = " My Story "
clean_title = title.strip() ## Removes leading and trailing whitespace
email = "Ada@example.com"
email_lower_case = email.lower()
size_bytes = 2_500_000
size_mb = size_bytes / 1_000_000
print(clean_title)
print(f"File size: {size_mb} MB")
print(f"Email (lowercase): {email_lower_case}")