print("===== Welcome to Simple Chatbot =====")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you.")
    elif user == "how are you":
        print("Bot: I am fine. How are you?")
    elif user == "what is your name":
        print("Bot: My name is Python Chatbot.")
    elif user == "thank you":
        print("Bot: You're welcome!")
    elif user == "bye":
        print("Bot: Goodbye! Have a great day.")
        break
    else:
        print("Bot: Sorry, I don't understand that.")