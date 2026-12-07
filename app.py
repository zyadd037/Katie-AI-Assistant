from Ai_service import (generate_chat_title , generate_ai_response , APIConnectionError , AuthenticationError , RateLimitError) 
from chat_storage import save_chats , load_chats ,SYSTEM_PROMPT
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Assistant",
    page_icon="❤️",
    layout = "wide"
)


if "chats" not in st.session_state:
    st.session_state.chats= load_chats()

    if not st.session_state.chats:
        st.session_state.chats = {
            "chat_1": [
                {
                "role":"system" , 
                "content":SYSTEM_PROMPT
                }
            ]
         }

    st.session_state.current_chat= list(
        st.session_state.chats.keys()
    )[0]

    st.session_state.chat_counter = 0 

    for chat_id in st.session_state.chats:
        if chat_id.startswith("chat_"):
            number_part = chat_id.split("_")[1]

            if number_part.isdigit():
                number = int(number_part)

                st.session_state.chat_counter = max(
                    st.session_state.chat_counter,
                    number
            )


# Custom CSS

st.markdown("""
<style>

/* Main Application */
.stApp {
    background-color: var(--background-color);
    color: var(--text-color);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color) !important;
    color: var(--text-color) !important;
}

/* Sidebar Text */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] label {
    color: var(--text-color) !important;
}

/* Sidebar Buttons */
[data-testid="stSidebar"] button {
    background-color: #7C3AED !important;
    color: white !important;
    border: 1px solid #8B5CF6 !important;
    border-radius: 10px !important;
    transition: all 0.2s ease;
}

/* Button Text */
[data-testid="stSidebar"] button p {
    color: inherit !important;
}

/* Button Hover */
[data-testid="stSidebar"] button:hover {
    border-color: var(--primary-color) !important;
}

/* Active Conversation */
[data-testid="stSidebar"] button[kind="primary"] {
    background-color: #5B21B6 !important;
    color: white !important;
    border: 1px solid #A78BFA !important;
    border-radius: 10px !important;
}

/* Active Conversation Text */
[data-testid="stSidebar"] button[kind="primary"] p {
    color: white !important;
}

/* Active Conversation Hover */
[data-testid="stSidebar"] button[kind="primary"]:hover {
    background-color: #4C1D95 !important;
    border: 1px solid #A78BFA !important;
    color: white !important;
}

/* User Messages */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background-color: color-mix(in srgb, var(--primary-color) 12%, var(--background-color));
    border: 1px solid color-mix(in srgb, var(--primary-color) 30%, transparent);
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 18px;
}

/* AI Messages */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background-color: var(--secondary-background-color);
    border: 1px solid color-mix(in srgb, var(--text-color) 18%, transparent);
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 18px;
}


/* Chat Input Design */

[data-testid="stChatInput"] {
    background-color: var(--secondary-background-color) !important;
    border: 1px solid #8B5CF6 !important;
    border-radius: 18px !important;
    transition: all 0.2s ease;
}

/* Focus Effect */

[data-testid="stChatInput"]:focus-within {
    border-color: #A78BFA !important;
    box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.15) !important;
}

/* Send Button */

[data-testid="stChatInput"] button {
    background-color: #7C3AED !important;
    color: white !important;
    border-radius: 10px !important;
}

/* Send Button Hover */

[data-testid="stChatInput"] button:hover {
    background-color: #5B21B6 !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:

    st.title("❤️Katie AI")

    st.caption("Your personal AI assistant ")

    st.divider() # line for making space between title and settings

    with st.expander("⚙️ AI Settings" , expanded = True):

        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1
        )

        st.write("Current Temperature:", temperature)

        response_length = st.selectbox(
            "Response length",
         ["Short" , "Medium" , "Long"]
     )

        length_instructions = {
            "Short" : "Answer briefly in a few sentences.",
            "Medium" : "Provide a balanced answer with explanation.",
            "Long" : "Provide a detailed answer with examples."
        }

        selected_instruction = length_instructions[response_length]

        st.header("Customize AI Behaviour")

        current_chat = st.session_state.current_chat 

        custom_prompt = st.text_area(
            "System Prompt",
            value = st.session_state.chats[current_chat][0]["content"],
            height = 150,
            key=f"system_prompt_{current_chat}"
        )

        if st.button("Apply instructions"):
            st.session_state.chats[current_chat][0]["content"] = custom_prompt
            save_chats()
            st.success("Instructions updated successfully")

    if st.button("Clear chat"):
        current_chat = st.session_state.current_chat
        chat_history = st.session_state.chats[current_chat]

        chat_history[:] = [chat_history[0]]
        save_chats()
        st.rerun()
      


    if st.button("New Chat"):
        st.session_state.chat_counter += 1
        new_chat_id = f"chat_{st.session_state.chat_counter}"
        st.session_state.chats[new_chat_id] = [
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            }

        ]

        st.session_state.current_chat = new_chat_id
        save_chats()
        st.rerun()

    st.header("Your conversations")


    for chat_id in list(st.session_state.chats.keys()):

        col1,col2 = st.columns([3,1])

        with col1:

            if chat_id == st.session_state.current_chat:
                button_type = "primary"

            else:
                button_type = "secondary"

            if st.button(
                chat_id , 
                key=chat_id,
                type = button_type,
                use_container_width= True
                ):

                st.session_state.current_chat = chat_id
                st.rerun()


        with col2:
            if st.button("🗑️", key=f"delete_{chat_id}"):
                # Dont allow deleting last conversation
                if len(st.session_state.chats) == 1:
                    st.warning("You must keep at least one conversation.")

                else:
                    del st.session_state.chats[chat_id]
                    
                    if st.session_state.current_chat == chat_id:
                        st.session_state.current_chat = next(  # next takes the first remaining conversation
                            iter(st.session_state.chats) # traverse on active conversations
                        )
                    save_chats()
                    st.rerun()

                


        
    chat_history = st.session_state.chats[
    st.session_state.current_chat
]

# Welcome Screen
if len(chat_history) == 1:

    st.html("""
    <div style="
        text-align: center;
        padding: 80px 20px;
    ">
        <h1 style="
            color: #8B5CF6;
            font-size: 42px;
            font-weight: bold;
            margin-bottom: 15px;
        ">
            ❤️ Welcome to Katie AI
        </h1>

        <p style="
            color: #9CA3AF;
            font-size: 19px;
            margin-bottom: 10px;
        ">
            Your personal AI assistant.
        </p>

        <p style="
            color: #9CA3AF;
            font-size: 16px;
        ">
            How can I help you today?
        </p>
    </div>
    """)

# Display previous messages

else:

    for message in chat_history:

        if message["role"] == "user":
            with st.chat_message("user", avatar=":material/person:"):
                st.write(message["content"])

        elif message["role"] == "assistant":
            with st.chat_message("assistant", avatar=":material/smart_toy:"):
                st.write(message["content"])

# Chat input
user_message = st.chat_input("Type your message here...")

if user_message:
    is_first_message = (
       len(chat_history) ==1
       and st.session_state.current_chat.startswith("chat_")
    )
        
    # Save user message
    chat_history.append({
        "role":"user", 
        "content":user_message
    })

    save_chats()

    if is_first_message:
        old_chat_id = st.session_state.current_chat

        try:    
            base_name = generate_chat_title(user_message)

        
        except Exception as e:
            base_name = "New Chat"
            st.warning(f"could not generate chat title : {e}")


        new_chat_id = base_name
        counter = 2

        while new_chat_id in st.session_state.chats:
            new_chat_id = f"{base_name} ({counter})"
            counter +=1
    
        st.session_state.chats[new_chat_id] = st.session_state.chats.pop(old_chat_id)

        st.session_state.current_chat = new_chat_id
        save_chats()


    # Display user message
    with st.chat_message("user",avatar=":material/person:"):
        st.write(user_message)

    # Generate AI response
    with st.chat_message("assistant",avatar=":material/smart_toy:"):

        with st.spinner("Katie is thinking... 💭"):

            try:

                messages = chat_history.copy()

                messages.insert(1, {
                    "role" : "system",
                    "content" : selected_instruction
                })

                ai_response = generate_ai_response(messages , temperature)

                # Save AI response
                chat_history.append({
                    "role": "assistant",
                    "content": ai_response
                })

                st.markdown(ai_response)

            except AuthenticationError:
                st.error("Invalid API key. Please check your Groq API key.")

            except RateLimitError:
                st.error("API usage limit exceeded. Please try again later.")

            except APIConnectionError:
                    st.error("Connection failed. Please check your internet connection.")

            except Exception as e:
                st.warning(
                        "Your message was saved, but Katie could not generate a response."
                        )
                st.error(f"An unexpected error occurred: {e}")
            finally : 
                save_chats()

            
    