import emoji

def emoji_maker():
    print("Welcome to the Emoji Maker!")
    print("Type a word or phrase, and I'll turn it into emojis!")
    print("For example: 'happy', 'heart', 'fire', etc.")
    
    while True:
        user_input = input("\nEnter a word or phrase (or type 'exit' to quit): ").strip().lower()
        if user_input == 'exit':
            print("Goodbye! Keep smiling 😊")
            break
        try:
            # Convert text to emoji using the emoji library
            emoji_output = emoji.emojize(f":{user_input}:", use_aliases=True)
            if emoji_output == f":{user_input}:":  # If no emoji found
                print("Sorry, no matching emoji found. Try another word!")
            else:
                print(f"Your emoji: {emoji_output}")
        except Exception as e:
            print(f"An error occurred: {e}")

# Run the emoji maker
emoji_maker()
