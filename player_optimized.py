import itertools
import math
import json
import sys
from collections import defaultdict

def _find_possible_answers(sample_space: set, pattern: tuple, guess: str) -> set:
    """A function that takes in a sample space, a state pattern, and a word guess that the pattern is based
    on and returns the possible other words that could be the right answer"""
    possible_answers = sample_space.copy()
    for letter_idx, state in enumerate(pattern):
        letter = guess[letter_idx]
        if state == 0:  # green
            possible_answers = {word for word in possible_answers 
                              if word[letter_idx] == letter}
        elif state == 1:  # yellow
            possible_answers = {word for word in possible_answers 
                              if letter in word and word[letter_idx] != letter}
        elif state == 2:  # gray
            possible_answers = {word for word in possible_answers 
                              if letter not in word}
    return possible_answers

def calculate_entropy(pattern_dict: dict, total_patterns: int) -> float:
    """Calculate entropy for a given pattern distribution"""
    entropy = 0
    for count in pattern_dict.values():
        probability = count / total_patterns
        if probability > 0:
            entropy += probability * math.log2(1/probability)
    return entropy

def main():
    # Load word list
    if sys.argv[1] == "big":
        with open("wordle-list.json", "r") as f:
            word_list = set(json.load(f))
    else:
        with open("words.csv", 'r') as f:
            word_list = set(f.read().split())

    sample_space = word_list
    # Pre-calculate all possible patterns
    all_patterns = list(itertools.product([0,1,2], repeat=5))
    
    while True:
        best_guess = None
        max_entropy = 0
        
        # Calculate entropy for each possible guess
        for guess in sample_space:
            # Use defaultdict to avoid explicit checking for key existence
            pattern_counts = defaultdict(int)
            
            # Count how many words in sample space match each pattern
            for word in sample_space:
                # Calculate the pattern that would result if 'word' were the answer
                pattern = tuple(0 if g == w else 1 if g in word else 2 
                              for g, w in zip(guess, word))
                pattern_counts[pattern] += 1
            
            # Calculate entropy for this guess
            entropy = calculate_entropy(pattern_counts, len(sample_space))
            print(f"{guess}: {entropy}")
            
            if entropy > max_entropy:
                best_guess = guess
                max_entropy = entropy

        print(f"\nBest guess: {best_guess}, Entropy: {max_entropy}")

        pattern = input("Enter pattern (0,1,2) or 'done' to end: ")
        if pattern == 'done':
            break
        pattern = tuple(map(int, pattern.split(",")))
        sample_space = _find_possible_answers(sample_space, pattern, best_guess)
        print(f"Remaining possibilities: {len(sample_space)}")
        print(sample_space)

if __name__ == "__main__":
    main()
