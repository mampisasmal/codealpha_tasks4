def get_response(user_input):
    if user_input.lower() == "hello":
        return "Hi!"
    elif user_input.lower() == "how are you":
        return "I'm fine, thanks!"
    elif user_input.lower() == "bye":
        return "Goodbye!"
    else:
        return "I'm sorry, I don't understand that."

def main():
    """
    Main function to run the chatbot loop.
    """
    print("Chatbot: Hello! How can I help you today?")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"Chatbot: {response}")
        if user_input.lower() == "bye":
            break

if __name__ == "__main__":
    main()
