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

# Return the list of all the possible wordle words in upper case
def load_words(path):
    words = []
    with open(path) as f:
        for line in f:
            words.append(line.strip().upper())
    return words


def assist(words):
    candidates = words
    guess = "CRANE"
    for attempt in range(6):
        print("Play: ", guess, "Then type in capital the initials of the colors you got, ex: YYBGG")
        first = input().upper()
        if first == "GGGGG":
            print("You won")
            break
        else:
            candidates = filter_candidates(candidates, guess, first)
            if len(candidates) == 0:
                print("Error")
                break
            print(f"Remaining words: {len(candidates)}")
            guess = candidates[0]



def main():
    words = load_words("answers.txt")
    assist(words)


if __name__ == "__main__":
    main()