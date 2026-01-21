import json

# Load intents
with open("chatbot/intents.json") as file:
    data = json.load(file)

def get_response(user_message):
    user_message = user_message.lower()

    for intent in data['intents']:
        for pattern in intent['patterns']:
            if pattern in user_message:
                return intent['responses'][0]

    return "Sorry, I didn't understand that. Can you rephrase?"
