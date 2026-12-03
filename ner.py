text = "Rahul lives in Mumbai"
words = text.split()

for w in words:
    if w == "Rahul":
        print(w, "PERSON")
    elif w == "Mumbai":
        print(w, "LOCATION")