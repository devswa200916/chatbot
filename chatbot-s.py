from decimal import ROUND_HALF_DOWN
from tkinter import BOTH
from turtle import shapetransform


def chatbot():
    print("Chatbot: Hello! I am your chatbot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()  # Getting user input and converting it to lowercase
        
        if user_input in ["hi", "hello"]:
            print("Chatbot: Hello! How can I help you?")
        
        elif user_input in ["how are you", "how are you doing"]:
            print("Chatbot: I am a programmer, but I'm doing great! How about you?")
        
        elif user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a great day!")
            break
        
        elif "your name" in user_input:
            print("Chatbot: I'm your friendly chatbot.")
        
        elif "help" in user_input:
            print("Chatbot: I can chat with you.")
        
        else:
            print("Chatbot: I'm not sure I understand that.")

# This block ensures the chatbot runs only when the script is executed directly
if __name__") ""