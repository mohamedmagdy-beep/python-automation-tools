def chatbot():
    print("Hi! I'm your assistant. Type 'bye' to exit")
    while True:
        msg = input("You: ").lower()
        if "bye" in msg: print("Bot: Bye!"); break
        elif "name" in msg: print("Bot: I'm PyBot")
        elif "help" in msg: print("Bot: I can chat, tell time, help with tasks")
        else: print("Bot: Interesting! Tell me more")
chatbot()
