import pathlib
import random
import contextlib
from string import ascii_letters, ascii_uppercase
from rich.console import Console
from rich.theme import Theme
console = Console(width=40, theme=Theme({"warning": "yellow on red"}))

NUM_LETTERS = 5
NUM_GUESSES = 6
WORDS_PATH = pathlib.Path(__file__).parent / "wordlist.txt"

def main():
    # Pre-process
    word = get_random_word(WORDS_PATH.read_text(encoding="utf-8").split("\n"))
    guesses = ["_" * NUM_LETTERS] * NUM_GUESSES

    # Process (main loop)
    with contextlib.suppress(KeyboardInterrupt):
        for guess_num in range(NUM_GUESSES):
            refresh_page(f"Guess {guess_num+1}")
            show_guesses(guesses, word)
            guesses[guess_num] = guess_word(prev_guess=guesses[:guess_num])

            if guesses[guess_num] == word:
                break

    # Post-process
    game_over(guesses, word, check= guesses[guess_num]==word)

def get_random_word(word_list):

    """Get a random five-letter word from a list of strings.

    ## Example:

    >>> get_random_word(["snake", "worm", "it'll"])
    'SNAKE'
    """
    
    if words := [word.upper() for word in word_list 
         if len(word)==NUM_LETTERS and all(letter in ascii_letters for letter in word)]:
        return random.choice(words)
    else:
        console.print(f"No {NUM_LETTERS} letter words in the word list...", style="warning")
        raise SystemExit()

def guess_word(prev_guess):
    guess = console.input(f"\nEnter guess: ").upper()
    if guess in prev_guess:
        console.print(f"You've already guessed {guess}.", style="warning")
        return guess_word(prev_guess)
    if len(guess) != NUM_LETTERS:
        console.print(f"Your guess must be {NUM_LETTERS} letters long.", style="warning")
        return guess_word(prev_guess)
    if any((invalid := letter) not in ascii_letters for letter in guess):
        console.print(f"Invalid character: '{invalid}', use only English characters.", style="warning")
        return guess_word(prev_guess)
    return guess

def show_guesses(guesses, word):
    letter_status = {letter: letter for letter in ascii_uppercase}

    for guess in guesses:
        style_guesses = [""] * NUM_LETTERS
        used = [False] * NUM_LETTERS  # Tracks which positions in word have been used
        guess_flags = [None] * NUM_LETTERS  # Will store "green", "yellow", or "gray"

        # First pass: mark greens
        for i in range(NUM_LETTERS):
            if guess[i] == word[i]:
                guess_flags[i] = "green"
                used[i] = True

        # Second pass: mark yellows and grays
        for i in range(NUM_LETTERS):
            if guess_flags[i] is not None:
                continue
            if guess[i] in word:
                for j in range(NUM_LETTERS):
                    if not used[j] and word[j] == guess[i]:
                        guess_flags[i] = "yellow"
                        used[j] = True
                        break
                if guess_flags[i] is None:
                    guess_flags[i] = "gray"
            else:
                guess_flags[i] = "gray"

        # Styling
        for i, status in enumerate(guess_flags):
            letter = guess[i]
            if status == "green":
                style = "bold white on green3"
            elif status == "yellow":
                style = "bold white on gold3"
            elif letter in ascii_letters:
                style = "bold white on grey42"
            else:
                style = "dim"
            style_guesses[i] = f"[{style}]{letter}[/]"

            # Update keyboard regardless of gray override
            if letter != "_":
                if status == "green":
                    letter_status[letter] = f"[bold white on green3]{letter}[/]"
                elif status == "yellow" and "green" not in letter_status[letter]:
                    letter_status[letter] = f"[bold white on gold3]{letter}[/]"
                elif "green" not in letter_status[letter] and "gold3" not in letter_status[letter]:
                    letter_status[letter] = f"[bold white on grey42]{letter}[/]"

        console.print("".join(style_guesses), justify="center")

    console.print("\n" + " ".join(letter_status.values()), justify="center")


def game_over(guesses, word, check):
    refresh_page("Game Over! Thanks for playing")
    show_guesses(guesses, word)

    if check:
        console.print(f"\n[bold white on green] Correct :party_popper: The word is {word} [/]")
    else:
        console.print(f"\n[bold white on red] Wrong :x: The word is {word} [/]")


def refresh_page(headline):
    console.clear()
    console.rule(f"[bold blue]:jigsaw: {headline} :jigsaw:[/]\n")
    


if __name__ == "__main__":
    main()




"""
def show_guesses(guesses, word):
    letter_status = {letter: letter for letter in ascii_uppercase}
    for guess in guesses:
        style_guesses = []
        for gue, wor in zip(guess, word):
            if gue == wor:
                style = "bold white on green3"
            elif gue in word:
                style = "bold white on gold3"
            elif gue in ascii_letters:
                style = "bold white on grey42"
            else:
                style = "dim"
            style_guesses.append(f"[{style}]{gue}[/]")
            if gue != "_":
                letter_status[gue] = f"[{style}]{gue}[/]"
        console.print("".join(style_guesses), justify="center")
    console.print("\n" + " ".join(letter_status.values()), justify="center")
"""