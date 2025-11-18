def chatbot_reply(message):
    msg = message.lower()


    if msg.strip() == "":
        return "You didn't type anything. Please write your message."
    #frustrated user
    elif "angry" in msg or "irritated" in msg or "not working" in msg or "issue" in msg:
        return "Sorry I understand you're facing a problem. I will try to help you."

    # Tecvhnical user
    elif "api" in msg or "server" in msg or "error" in msg:
        return "It looks like a technical question. You can try checking your API key or server settings."

    #Business userrelated 
    elif "business" in msg or "client" in msg or "meeting" in msg:
        return "Okay let me know what business information you need."

    # human help
    elif "human" in msg or "agent" in msg or "not solved" in msg :
        return "I am transferring your issue to a human agent."

    else:
        return "I am here to help you. Please tell me what problem you're facing."


def chatbot():
    print("Welcome to the support Chatbot!")
    print("Type 'exit' to end the chat.\n" )
    while True:
        user_msg = input("You: ") 
        if user_msg.lower() == 'exit':
            print ("Bot: Thank you! Have a nice day.")
            break
        reply = chatbot_reply(user_msg)
        print("Bot:", reply)

chatbot()



