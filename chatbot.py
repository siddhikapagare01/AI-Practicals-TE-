def chatbot():
    print("Welcome to ShopEasy Customer Support! How can I assist you today?")
    print("You can ask about store hours, return policy, or product info.")
    print("Type 'bye' to exit the chat.\n")

    while True:
        user_input = input("You: ").lower()

        if any(word in user_input for word in ["hi", "hello", "hey"]):
            print("Bot: Hello! How can I help you today?")

        elif "hours" in user_input or "open" in user_input:
            print("Bot: Our store is open from 9 AM to 9 PM, Monday to Saturday.")

        elif "return" in user_input or "refund" in user_input:
            print("Bot: You can return products within 30 days of purchase with a receipt.")

        elif "product" in user_input or "info" in user_input:
            print("Bot: Please specify the product you want information about.")

        elif "laptop" in user_input:
            print("Bot: We have a range of laptops from brand X and Y, starting at $799.")

        elif "phone" in user_input:
            print("Bot: Our latest smartphones include model A and B with great discounts!")

        elif "thanks" in user_input or "thank you" in user_input:
            print("Bot: You're welcome! Is there anything else I can assist you with?")

        elif user_input in ['bye', 'exit', 'quit']:
            print("Bot: Thank you for visiting ShopEasy. Have a great day!")
            break

        else:
            print("Bot: Sorry, I didn't understand that. Please ask about store hours, return policy, or products.")

if __name__ == "__main__":
    chatbot()

'''
Welcome to ShopEasy Customer Support! How can I assist you today?
You can ask about store hours, return policy, or product info.
Type 'bye' to exit the chat.
'''