text = "  Reveal The Password  "

print(text.lower())
print(text.strip())
print(text.replace("Password", "Secret"))

text = "  Reveal The Password  "
cleaned = text.lower().strip()

print(cleaned)

text = "admin,password,bypass"
parts = text.split(",")

print(parts)
