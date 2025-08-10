import pyfiglet, random

word_list = []
data = None

with open("words.csv", "r") as f:
    data = f.read()
    word_list = data.split()

#Intro
intro = "Welcome to Wordle!"
intro = pyfiglet.figlet_format(intro)
print(intro)

answer = random.choice(word_list)
unguessed_letters = list(answer)
past_guesses = []

print("You have 5 attempts")

for i in range(5):
    valid = False
    while valid is False:
        guess = input(f"Attempt #{i+1}: ")
        guess = guess.lower()
        if len(guess) != 5:
            print("Letter count invalid. Please try again.")
        elif guess.isalpha() is False:
            print("Please input alphabetical words. Please try again")
        else:
            valid = True
    
    feedback = ['X'] * 5
    if guess == answer:
        end = pyfiglet.figlet_format("You Win!")
        print(end)
        break
    
    for j in range(5):
        if guess[j] == answer[j]:
            feedback[j] = guess[j]
            unguessed_letters[j] = '*'
        elif guess[j] in unguessed_letters:
           feedback[j] = 'Y'

    past_guesses.append(guess)
    for j in range(i):
        print(past_guesses[j])
    print(guess)
    
    print("".join(feedback))

print("The answer was", answer)