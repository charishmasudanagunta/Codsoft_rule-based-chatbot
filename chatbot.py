print("Simple Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")
    
    elif "how are you" in user:
        print("Bot: I am doing well. Thank you for asking!")
    
    elif "your name" in user:
        print("Bot: I am a simple Python chatbot.")
    
    elif "help" in user:
        print("Bot: I can answer basic questions like greetings, name, and time.")
    
    elif "time" in user:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)
    
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    
    else:
        print("Bot: Sorry, I don't understand that.")