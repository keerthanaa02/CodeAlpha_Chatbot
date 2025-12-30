def chatbot():
    print("Welcome to CodeAlpha Chatbot!")
    print("Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi"]:
            print("Bot: Hi!")
        elif user_input in ["how are you", "how are you?"]:
            print("Bot: I'm fine, thanks!")
        elif user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

# Run chatbot
chatbot()