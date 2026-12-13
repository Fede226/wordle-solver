# Returns G/Y/B feedback for a guess against a secret word
def get_feedback(guess, secret):
    result = ["B", "B", "B", "B", "B"]
    bag = []
    for i in range(5):
        if guess[i] == secret[i]:
            result[i] = "G"
        else:
            bag.append(secret[i])
    for i in range(5):
        if result[i] == "G":
            continue
        elif guess[i] in bag:
            result[i] = "Y"
            bag.remove(guess[i])
    return "".join(result)

# Returns a list of words that match the feedback of the guessed one
def filter_candidates(candidates, guess, feedback):
    possibles = []
    for w in candidates:
        if get_feedback(guess, w) == feedback:
            possibles.append(w)
    return possibles

# Return the list of all the possible wordle words in lower case
def load_words(path):
    words = []
    with open(path) as f:
        for line in f:
            words.append(line.strip().upper())
    return words



def main():


    words = ["CRANE", "CRATE", "CRAZE", "GRACE", "TRACE", "BRAKE"]
    print(filter_candidates(words, "CRATE", "GGGBG"))  # ['CRANE', 'CRAZE']
    print(filter_candidates(words, "TRACE", "BGGGG"))  # ['GRACE']
    print(filter_candidates(words, "BRAKE", "BGGBG"))  # ['CRANE', 'CRATE', 'CRAZE', 'GRACE', 'TRACE']
    print(filter_candidates(words, "CRATE", "BBBBB"))  # []


if __name__ == "__main__":
    main()