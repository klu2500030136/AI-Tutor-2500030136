word = input("Enter a word: " ) or "Python" 

print("word: ", word)
print("length of the word: ", len(word))

characters = list(word)
print("Characters in the given word: ", characters)

pairs = list(zip(characters,characters[1:]))

print("Adjacent pairs of characters in the given word: ", pairs)

