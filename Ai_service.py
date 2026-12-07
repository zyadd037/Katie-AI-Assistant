# this file is responsible for Making connection with Groq 
import streamlit as st
from groq import (Groq,APIConnectionError,AuthenticationError,RateLimitError)
import os  # Environment variables
from dotenv import load_dotenv  # dotenv is responsible for reading env file 

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = None

if not api_key:
    raise ValueError("Groq API Key not found!")

    
client = Groq(
    api_key=api_key,
    max_retries=3
)


def generate_chat_title(user_message):

    prompt = f"""
    Create a short and meaningful title for this conversation.
    Maximum 5 words.
    Return only the title without quotation marks.

    user message: {user_message}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    title = response.choices[0].message.content.strip()

    return title



def generate_ai_response(messages, temperature):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=temperature
    )

    ai_response = response.choices[0].message.content

    if not ai_response or not ai_response.strip():
        raise ValueError("AI returned an empty response.")

    return ai_response


