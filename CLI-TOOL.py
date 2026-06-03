from languageStore import languageDict
from sentenceCleaner import cleaner
from toneTagger import toneTagger
from TranslationLog import add_entry
# when i was running this all imported files were being executed before this file so i added if __name__ == "__main__": in each file .

print("Welcome to Translation CLI Tool!")
print("Available Languages")
for key in languageDict:
    print(key)
    
try:
    sentence=input("Enter Sentence: ")
    if sentence.strip() == "":
        raise ValueError("Sentence cannot be empty!")
    if sentence.strip().isnumeric(): # If sentence contains only numbers with no actual words: isnumeric() returns True if string is all numbers.
        raise ValueError("Sentence cannot be only numbers!")
    
    language = input("Choose language: ")
    if language not in languageDict:
        raise ValueError("Language not available!")
    # raise stops execution and jumps to except
    
    clean= cleaner(sentence)
    tone= toneTagger(sentence)
    entry=add_entry(clean,language,tone)
    print("Original Text : ", sentence)
    print("Cleaned Text  :", clean)
    print("Language : ", language)
    print("Tone : ", tone)
    print("Date : ", entry["Date"])
except ValueError as e:
    print("Error: ", e)
    
 

