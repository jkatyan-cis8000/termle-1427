#!/usr/bin/env python3
"""
Wordle Game Logic
Implements core Wordle mechanics: guessing, validation, and color-coded feedback.
"""

import random

# Color codes for terminal output
GREEN = '\033[92m'   # Correct letter in correct position
YELLOW = '\033[93m'  # Correct letter in wrong position
GRAY = '\033[90m'    # Letter not in word
RESET = '\033[0m'    # Reset color


def load_words(filename='words.txt'):
    """Load words from the word list file."""
    with open(filename, 'r') as f:
        return [line.strip().upper() for line in f if line.strip()]


def get_random_word(words):
    """Select a random word from the list."""
    return random.choice(words)


def validate_guess(guess, word_list):
    """Validate that the guess is a valid 5-letter word."""
    guess = guess.upper()
    if len(guess) != 5:
        return False, "Guess must be exactly 5 letters."
    if not guess.isalpha():
        return False, "Guess must contain only letters."
    if guess not in word_list:
        return False, "Word not found in dictionary."
    return True, guess


def get_color_feedback(guess, solution):
    """
    Compare guess to solution and return color-coded feedback.
    
    Returns a list of tuples: (letter, color_code)
    """
    result = []
    solution_letters = list(solution)
    guess_letters = list(guess)
    
    # First pass: find green letters (correct position)
    for i in range(5):
        if guess_letters[i] == solution_letters[i]:
            result.append((guess_letters[i], GREEN))
            solution_letters[i] = None  # Mark as used
            guess_letters[i] = None
        else:
            result.append((guess_letters[i], None))  # Will determine later
    
    # Second pass: find yellow letters (wrong position)
    for i, (letter, color) in enumerate(result):
        if color is None and letter in solution_letters:
            result[i] = (letter, YELLOW)
            # Mark first occurrence as used
            solution_letters[solution_letters.index(letter)] = None
        elif color is None:
            result[i] = (letter, GRAY)
    
    return result


def format_feedback(feedback):
    """Format the feedback for display in the terminal."""
    return ''.join(f"{color}{letter}{RESET}" for letter, color in feedback)


def play_game():
    """Main game loop for interactive play."""
    # Load words
    words = load_words()
    if not words:
        print("Error: No words loaded!")
        return
    
    # Select solution
    solution = get_random_word(words)
    
    print(f"Welcome to Wordle!")
    print(f"Guess the 5-letter word. You have 6 attempts.")
    print(f"{GREEN}GREEN{RESET} = correct letter, correct position")
    print(f"{YELLOW}YELLOW{RESET} = correct letter, wrong position")
    print(f"{GRAY}GRAY{RESET} = letter not in word")
    print()
    
    # Game loop
    attempts = 0
    max_attempts = 6
    
    while attempts < max_attempts:
        attempts += 1
        print(f"Attempt {attempts}/{max_attempts}")
        
        # Get user input
        guess = input("Your guess: ").strip().upper()
        
        # Validate
        valid, message = validate_guess(guess, words)
        if not valid:
            print(f"{GRAY}INVALID{RESET}: {message}")
            attempts -= 1  # Don't count invalid guesses
            continue
        
        # Check for win
        if guess == solution:
            feedback = get_color_feedback(guess, solution)
            print(format_feedback(feedback))
            print(f"{GREEN}YOU WIN!{RESET} The word was {solution}")
            return
        
        # Show feedback
        feedback = get_color_feedback(guess, solution)
        print(format_feedback(feedback))
    
    # Lose condition
    print(f"{GRAY}GAME OVER{RESET} You ran out of attempts.")
    print(f"The word was: {YELLOW}{solution}{RESET}")


if __name__ == '__main__':
    play_game()