# wordle-solver

A Wordle assistant in Python, built step by step. The goal is a solver based on information theory (work in progress).

## How it works

The program starts with the 2,315 official Wordle answers and narrows them down after every guess:

1. It suggests a word to play.
2. You play it on Wordle and type the colors you got.
3. It keeps only the words that would have produced exactly that feedback.
4. Repeat until solved.

## Usage

```bash
python wordle.py
```

Type the feedback with one letter per square:

| Letter | Color  |
|--------|--------|
| `G`    | green  |
| `Y`    | yellow |
| `B`    | gray   |

Example: `BYBBB`.

## Project structure

- `wordle.py`: feedback calculation, candidate filtering, word loading, assistant mode
- `answers.txt`: the 2,315 possible answers

## Roadmap

- [x] Feedback function, with repeated letters handled correctly
- [x] Candidate filtering
- [x] Interactive assistant mode
- [ ] Benchmark over all 2,315 words
- [ ] Letter-frequency strategy
- [ ] Entropy-based strategy
- [ ] Automated tests