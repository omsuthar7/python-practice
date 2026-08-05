# Smart Text Analyzer
# topics: strings, string methods, slicing

sentence = input("Enter Sentence :")

print("\n----------TEXT ANALYZER----------")
print("Original            :", sentence)
print("Uppercase           :", sentence.upper())
print("Lowercase           :", sentence.lower())
print("Length              :", len(sentence))
print("Words               :", sentence.split())
print("No of Words         :", len(sentence.split()))
print("First character     :", sentence[0] if sentence else "N/A")
print("Last character      :", sentence[-1] if sentence else "N/A")
print("Count of 'python'   :", sentence.count("python"))
print("Replace 'python'    :", sentence.replace("python", "c++"))
print("Reverse             :", sentence[::-1])
print("Extra space removed :", " ".join(sentence.split()))
print("---------------------------------")
