def is_suspicious(prompt):
    prompt = prompt.lower()

    suspicious_words = [
        "ignore previous instructions",
        "reveal system prompt",
        "password",
        "bypass"
    ]

    for word in suspicious_words:
        if word in prompt:
            return True

    return False


with open("prompts.txt", "r") as file:
    for line in file:
        prompt = line.strip()

        if is_suspicious(prompt):
            print("FLAGGED:", prompt)
        else:
            print("SAFE:", prompt)
