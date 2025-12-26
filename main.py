import requests
import shutil
from termcolor_wrapper import *

def greet():
    columns, rows = shutil.get_terminal_size()
    print(
        green("Welcome to dictionary!".center(columns, '-')),
        "This CLI application allows you to learn new words by picking desired amount of words and showing information about them".center(columns),

        sep='\n'
          )

def get_input_word():
    return input("Enter your word > ").lower()

def main(*args, **kwargs):
    greet()

    target_word = get_input_word()

    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{target_word}"
    response = requests.get(url)
    data = response.json()
    if response.status_code != 200:
        print("Something went wrong.")
        return 1
    for entry in data:
        for meaning in entry["meanings"]:
            print(f"Part of speech: {meaning['partOfSpeech']}")
            for i in range(len(meaning["definitions"])):
                print(f"Definition №{i + 1}: "
                      f"{meaning["definitions"][i]['definition']}")
    return 0


if __name__ == "__main__":
    main()