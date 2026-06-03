languageDict={"hindi":{"code":"hi",
                       "script": "Devanagari"},
              "tamil":{"code":"ta",
                       "script": "tamil"},
              "bengali":{"code":"bn",
                         "script":"bengali"},
              "kannada":{"code":"kn",
                         "script":"kannada"},
              "telugu":{"code":"te", 
                        "script":"telugu"}
              }


if __name__ == "__main__": #  Run this file directly → test code runs ✅Import this file → test code is skipped ✅
    for lang,details in languageDict.items(): #key and value is just a variable
        # print(key,value)
        # print(key," -> ","code: ", value.get("code")," ", "|"," ","script: ", value.get("script"))
        # print(f"{key.title()} → Code: {value['code']} | Script: {value['script']}")
        print(lang,"->", end=" ")
        for key, value in details.items():
            print(key,":",value, end=" | ")# by default in print end="\n", that's why it print on nextLine
        print()


# f" " — lets you write variables directly inside the string
# .title() — auto capitalizes first letter (hindi → Hindi)
# value['code'] — slightly cleaner than .get() when key always exists