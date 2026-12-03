text = "I love natural language processing"
words = text.split()

for i in range(len(words)-1):
    print(words[i], words[i+1])