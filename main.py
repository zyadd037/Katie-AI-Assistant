import os
from dotenv import load_dotenv
from groq import Groq


# Load environment variables
load_dotenv()

#getting API key !!
api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key =api_key)

chat_history = [
    {
        "role" : "system",
        "content":"You are a friendly AI assistant. Remember the conversation context"
    }

]


def chat_with_ai(user_message):
    chat_history.append({
    "role": "user",
    "content": user_message
    })

    # Send conversation to AI
    try: 

        response = client.chat.completions.create(
          model="openai/gpt-oss-120b",
          messages=chat_history,
    )


        ai_response = response.choices[0].message.content

    except Exception as e:
        print("an error accoured:" , e)
        return "sorry something went wrong!"

    # Save AI response
    chat_history.append({
        "role": "assistant",
        "content": ai_response
    })

    return ai_response


# Start conversation
while True:

    user_message = input("You:")

    if user_message.strip():
        print("AI please enter a message !")
        continue

    response = chat_with_ai(user_message)
    print("AI:", response)
