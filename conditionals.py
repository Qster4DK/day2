message = input("Enter a message: ").lower()

if "password" in message:
    print("Flagged: contains sensitive keyword")
elif "admin" in message:
    print("Medium risk")
elif "ignore previous instructions" in message:
    print("Prompt injection attempt")
else:
    print("Looks okay")
