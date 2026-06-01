def chatbot(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    
    elif "name" in user_input:
        return "I am a simple AI Chatbot!"
    
    elif "how are you" in user_input:
        return "I am doing great! Thanks for asking."
    
    elif "time" in user_input:
        return "Sorry, I cannot check time right now."
    
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    
    else:
        return "Sorry, I don't understand. Can you rephrase?"

print("Chatbot is running! Type 'bye' to exit.")

while True:
    user = input("You: ")
    response = chatbot(user)
    print("Bot:", response)
    if user.lower() == "bye":
        break
