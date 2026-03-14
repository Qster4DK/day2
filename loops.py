words = ["hello", "admin", "safe", "password"]

for word in words:
    if word == "admin" or word == "password":
        print(word, "-> suspicious")
    else:
        print(word, "-> okay")

count = 0

while count < 5:
    print("Count is", count)
    count += 1
