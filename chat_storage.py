import os
import json
import streamlit as st

SYSTEM_PROMPT = "You are a friendly AI assistant. Remember the conversation context."


def save_chats():
    with open("chats.json", "w") as file:
        json.dump(st.session_state.chats, file, indent=4)


def load_chats():

    default_chats = {
        "chat_1": [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
    }

    if os.path.exists("chats.json"):

        try:
            with open("chats.json", "r") as file:
                data = json.load(file)

            if not isinstance(data, dict) or not data:
                st.warning("Invalid chat history format")
                return default_chats

            for chat_id, chat_message in data.items():

                if not isinstance(chat_id, str):
                    st.warning("Invalid chat ID")
                    return default_chats

                if not isinstance(chat_message, list):
                    st.warning("Chat is not a list")
                    return default_chats

                if not chat_message:
                    st.warning("Empty chat history")
                    return default_chats

                for message in chat_message:

                    if not isinstance(message, dict):
                        st.warning("Chat is not a dictionary")
                        return default_chats

                    if "role" not in message or "content" not in message:
                        st.warning("Invalid chat message format")
                        return default_chats

                    if message["role"] not in ["system", "user", "assistant"]:
                        st.warning("Invalid role")
                        return default_chats

                    if not isinstance(message["content"], str):
                        st.warning("Invalid content format")
                        return default_chats

                if chat_message[0]["role"] != "system":
                    st.warning("System message must be first!")
                    return default_chats

            return data

        except json.JSONDecodeError:
            st.warning("Chat history file is corrupted")

    return default_chats
