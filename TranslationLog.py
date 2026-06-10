from datetime import date
import json
try:
    with open("log.json", "r") as f:
        log = json.load(f)
except FileNotFoundError:
    log = []

def add_entry(text, language, tone):
    entry={"text":text,
           "language":language,
           "tone":tone,
           "Date": str(date.today())}
    log.append(entry)
    with open("log.json", mode="w") as log_file:
        json.dump(log,log_file, indent=4)
    return entry

def show_log():
    for i in log:
        for key,value in i.items():
            print(key,": ",value, end=" | ")
        print()

if __name__ == "__main__":
    text=input("Enter text: ")
    language=input("Enter language: ")
    tone=input("Enter tone: ")
    add_entry(text, language, tone)
    show_log()