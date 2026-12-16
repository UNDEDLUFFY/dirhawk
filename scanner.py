def count_wordlist():
    wordpath = input("Enter wordlist: ")

    with open(wordpath, "r") as files:
        total = sum(1 for word in files if word.strip())

    return wordpath, total


def load_wordlist(wordpath):
    with open(wordpath, "r") as files:
        for word in files:
            directory = word.strip()

            if directory:
                yield directory