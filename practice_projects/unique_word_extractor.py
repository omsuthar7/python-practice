# Unique Word Extractor (using sets)
# topics: strings, split()/join(), sets

para = input("Enter paragraph :")

words = para.split()                       # split into words, removes extra whitespace
unique = set(words)

no_of_repeated_words = len(words) - len(unique)
character_count = len("".join(words))      # character count excluding spaces

print("----------UNIQUE WORDS----------")
print("Original Text         :", para)
print("Words                 :", words)
print("Total words           :", len(words))
print("Unique Words          :", unique)
print("No of repeated words  :", no_of_repeated_words)
print("Character count       :", character_count)


# logical questions:
# What is the difference between list and set?
# How does set remove duplicates?
# Why are sets unordered and unique?
# How does .split() work?
# Why does join() remove spaces?
