from datetime import date
log=[]

def add_entry(text, language, tone):
    entry={"text":text,
           "language":language,
           "tone":tone,
           "Date":date.today()}
    log.append(entry)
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