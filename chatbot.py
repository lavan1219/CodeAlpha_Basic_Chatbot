print("===================================")
print("      Basic Python Chatbot")
print("===================================")
print("Type 'bye' to exit the chatbot.\n")

while True:

    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Bot: My name is CodeAlpha Chatbot.")

    elif user == "who created you":
        print("Bot: I was created by Lavan Kumar using Python.")

    elif user == "help":
        print("Bot: You can say hello, hi, how are you, what is your name, who created you, or bye.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")