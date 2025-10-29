import re

text = "Contact: alice@example.com or visit https://example.com"
email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
url_pattern = r"https?://\S+"

emails = re.findall(email_pattern, text)
url = re.search(url_pattern, text)
print("Emails:", emails)
print("URL:", url.group(0) if url else None)
