# word level tokenization

text = input("Enter a sentence: ") or "I love programming in Python."

tokens = text.split()
print("Text:",text)
print("Tokens:", tokens)
print("length of tokens:", len(tokens))

