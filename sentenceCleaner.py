# sentence="      Hello This is my     first python project" #strings are immutable
def cleaner(sentence):
    sentence=" ".join(sentence.split()) #split() returns a LIST, not a string
    # join() : It returns a STRING
    # " ".join(words)
    # 👉 means: take each word, join using " " (space). “Put a space between each word while joining”
    # sentence=sentence.strip() this removes start and end space only.
    sentence= sentence.lower()
    # print(result) 
    seen = []
    for word in sentence.split():
        if word not in seen:
            seen.append(word)
    return " ".join(seen)

if __name__ == "__main__":
    sentence = input("Enter sentence: ")
    print(cleaner(sentence))  # now only runs when you run this file directly from here not in imported one

#text = "Hello   world"
# print(text.split(" "))

# 👉 Output:
# ['Hello', '', '', 'world']
# ❗ Now it splits only on single space, so extra spaces create empty strings
