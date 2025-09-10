import random
import json

# Sample vocabulary data (English to French)
vocabulary = {
    "hello": "bonjour",
    "goodbye": "au revoir",
    "please": "s'il vous plaît",
    "thank you": "merci",
    "yes": "oui",
    "no": "non",
    "excuse me": "excusez-moi",
    "sorry": "désolé",
    "water":"eau",
    "food":"nourriture"
}

# Save vocabulary to a JSON file
with open("vocabulary.json", "w") as file:
    json.dump(vocabulary, file)

# Load vocabulary from JSON file
def load_vocabulary():
    with open("vocabulary.json", "r") as file:
        return json.load(file)

# Quiz function
def language_quiz():
    vocab = load_vocabulary()
    words = list(vocab.keys())
    random.shuffle(words)
    
    print("Welcome to the Language Learning Quiz!")
    print("Translate the following words into French:")
    
    score = 0
    for word in words:
        answer = input(f"What is the French word for '{word}'? ").strip().lower()
        if answer == vocab[word]:
            print("Correct! 🎉")
            score += 1
        else:
            print(f"Oops! The correct answer is '{vocab[word]}'.")
    
    print(f"\nQuiz Complete! Your score: {score}/{len(words)}")
    if score == len(words):
        print("Amazing! You're a language master! 🌟")
    elif score > len(words) // 2:
        print("Great job! Keep practicing! 💪")
    else:
        print("Don't worry, practice makes perfect! 😊")

# Run the quiz
if __name__ == "__main__":
    language_quiz()
