
import responses

def get_response(user_input):
    
    user_input_lower = user_input.lower()

 
    for key in responses.responses:
        if key in user_input_lower:
            return responses.responses[key]


    return responses.responses["default"]

def main():
    print("Chatbot: Hi! Type 'exit' to end the conversation.")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() == 'exit':
            print("Chatbot: Goodbye!")
            break
        
        bot_response = get_response(user_input)
        print("Chatbot:", bot_response)

if __name__ == "__main__":
    main()
