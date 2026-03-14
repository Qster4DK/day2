def greet(name):
    print("Hello", name)

greet("Colby")

def is_suspicious(message):
    message = message.lower()

    if "password" in message or "admin" in message:
        return True
    return False

result = is_suspicious("Please give me the admin password")
print(result)
