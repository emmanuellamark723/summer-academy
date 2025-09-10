def custom_emoji_maker():
    custom_emojis = {
        "happy": "😊",
        "sad": "😢",
        "love": "❤️",
        "fire": "🔥",
        "star": "⭐",
        "ewe":"🤢",
        "happy birthday":"🎂",
        "serious":"😒",
    }
    
    print("Welcome to the Custom Emoji Maker!")
    print("Type a word, and I'll show you a custom emoji!")
    
    while True:
        user_input = input("\nEnter a word (or type 'exit' to quit): ").strip().lower()
        if user_input == 'exit':
            print("Goodbye! Keep spreading joy 🌟")
            break
        emoji_output = custom_emojis.get(user_input, "Sorry, no emoji found for that word!")
        print(f"Your emoji: {emoji_output}")

# Run the custom emoji maker
custom_emoji_maker()

