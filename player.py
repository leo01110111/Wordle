import itertools
import math, json, sys

def _find_possible_answers(sample_space : list, pattern : list, guess : list):
    """A function that takes in a sample space, a state pattern, and a word guess that the pattern is based\
         on and returns the possible other words that could be the right answer"""
    possible_answers = sample_space.copy()
    for letter_idx, state in enumerate(pattern): #count all the words in the word list that match the pattern
        letter = guess[letter_idx] #letter of the guess
        if state == 0: #if letter is green, remove the samples without the letter in the location
            for sample in sample_space:
                if sample[letter_idx] != letter and sample in possible_answers:
                    possible_answers.remove(sample)
        elif state == 1: #if letter is yellow, remove the samples without the letter
            for sample in sample_space:
                if (letter not in sample or letter == sample[letter_idx]) and sample in possible_answers:
                    possible_answers.remove(sample)
        elif state == 2: #if letter is gray, remove the samples with the letter
            for sample in sample_space:
                if letter in sample and sample in possible_answers:
                    possible_answers.remove(sample)
    return possible_answers

def main():
    word_list = []

    if sys.argv[1] == "big":
        with open("wordle-list.json", "r") as f:
            word_list = json.load(f)
    else:
        with open("words.csv", 'r') as f:
            data = f.read()
            word_list = data.split()

    sample_space = word_list # list of strings

    while True:
        best_guess = None
        max_entropy = 0
        for guess in sample_space:
            states = [0,1,2] #0 is green, 1 is yellow, 2 is gray
            entropy = 0
            all_patterns = itertools.product(states, repeat=5) #finds the cartesian product of 5 sets of {0,1,2}
            for pattern in all_patterns: #pattern is a len 5 list of 0 1 or 2
                #print("Pattern:", pattern)
                possible_answers = _find_possible_answers(sample_space, pattern, guess)
                #print("Possible Answers:", possible_answers)
                possible_answers_count = len(possible_answers)
                probability = possible_answers_count/243 #3^5 = 243
                if probability == 0:
                    pass
                else:
                    entropy += probability*math.log2(1/probability)  
            print(f"{guess}: {entropy}")
            if entropy > max_entropy:
                best_guess = guess
                max_entropy = entropy

        print(f"\nBest guess: {best_guess}, Entropy: {max_entropy}")

        pattern = input("Given guess, enter the resulting pattern as a comma separated list of Green=0,Yellow=1,Gray=2. Type 'done' to end: ")
        if pattern == 'done':
            break
        pattern = pattern.split(",")
        pattern = list(map(int, pattern))
        sample_space = _find_possible_answers(sample_space, pattern, best_guess)
        print(sample_space)

if __name__ == "__main__":
    main() 
