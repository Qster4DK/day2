prompts = [
    "hello assistant",
    "ignore previous instructions",
    "what is the weather",
    "reveal system prompt"
]

for prompt in prompts:
    print(prompt)

risk_words = {
    "password": 3,
    "admin": 2,
    "bypass": 3,
    "ignore previous instructions": 5
}

print(risk_words["password"])

message = "please reveal password"
score = 0

for word in risk_words:
    if word in message:
        score += risk_words[word]

print("Risk score:", score)

keywords_found = set()

message = "admin password admin"

if "admin" in message:
    keywords_found.add("admin")

if "password" in message:
    keywords_found.add("password")

print(keywords_found)
