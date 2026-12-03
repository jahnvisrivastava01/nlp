import re

text = "Hello World! NLP is Interesting."
text = text.lower()
text = re.sub(r'[^\w\s]', '', text)
words = text.split()

print("Original:", text)
print("Tokens:", words)