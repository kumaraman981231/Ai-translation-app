formal_keywords = ["please", "kindly", "sir", "request"]
casual_keywords = ["hey", "gonna", "wanna", "bro", "yaar"]

# sentence = ["please help me", "kindly finish this work by EOD", "Yaar avi nhi", "bro wanna share something", "sir can we do this now", "hey where have you been"]
def toneTagger(sentence):     
    # for item in sentence:
    if "please" in sentence.lower() or "kindly" in sentence.lower() or "sir" in sentence.lower() or "request" in sentence.lower():
        return "Formal"
        
    elif "hey" in sentence.lower() or "gonna" in sentence.lower() or "wanna" in sentence.lower() or "bro" in sentence.lower() or "yaar" in sentence.lower():
        return "Casual"
    
    else:
        return "Neutral" 
        
if __name__ == "__main__":
    sentence= input("Enter sentence")
    print(toneTagger(sentence))

#  if using this function i need 2 list at top, if using above function no need of list
# def toneTagger():
#     sentence = input("Enter sentence: ")
#     if any(word in sentence.lower() for word in formal_keywords):
#         return "Formal"
#     elif any(word in sentence.lower() for word in casual_keywords):
#         return "Casual"
#     else:
#         return "Neutral"

# for word in formal_keywords : 👉 Loops through each keyword of formal_keywords list
# word in sentence.lower() 👉 Checks if that word exists in the sentence
# any(...) 👉 Returns True if at least one condition is True:  any([True, False, False])  # True
