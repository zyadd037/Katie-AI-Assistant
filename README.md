Katie AI ✨– Personal AI Assistant

Katie AI is a personal AI assistant built with Python and Streamlit. It uses the Groq API to generate AI-powered responses through an interactive chat interface.

The application allows users to manage multiple conversations, customize AI behavior, and save chat history locally for future sessions.

----------

## ✨ Features

- **AI-Powered Conversations:** Generate intelligent responses using Groq API.
- **Multiple Chats:** Create, switch between, and delete conversations.
- **Chat History Persistence:** Automatically save and restore conversations using JSON.
- **Custom System Instructions:** Customize the assistant's behavior for each conversation.
- **Adjustable Temperature:** Control the creativity of AI responses.
- **Response Length Control:** Choose between short, medium, and long responses.
- **Automatic Chat Titles:** Generate meaningful conversation titles automatically.
- **Error Handling:** Handle API errors and connection failures gracefully.
- **Modern User Interface:** Interactive chat interface built with Streamlit.

--------

## 🛠️ Technologies Used

- **Python:** Main programming language.
- **Streamlit:** Building the interactive web interface.
- **Groq API:** Generating AI-powered responses.
- **JSON:** Storing and managing chat history.
- **Python-dotenv:** Managing environment variables securely.
- **Git & GitHub:** Version control and project hosting.

--------

## 📁 Project Structure

```text
Katie-AI-Assistant/
│
├── app.py              # Main Streamlit application
├── Ai_service.py      # Groq API integration and AI functions
├── chat_storage.py    # Chat saving and loading
├── main.py            # Original terminal-based version
├── requirements.txt   # Project dependencies
├── .gitignore         # Files excluded from Git
└── README.md          # Project documentation
```
---------
## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/zyadd037/Katie-AI-Assistant.git
cd Katie-AI-Assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```
Replace `your_groq_api_key` with your actual API key.

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

----------

## 🚀 Usage

1. Launch the application using Streamlit.
2. Start a new conversation or select an existing chat.
3. Type your message in the chat input.
4. Customize the assistant's behavior using the sidebar settings.
5. Your conversations will be saved automatically and restored when you reopen the application.

------------

## Screenshots

### Home Page

![Katie AI Assistant Home Page](app.png)


--------------------

## 🔒 Security

- API keys are stored in environment variables using a `.env` file.
- The `.env` file is excluded from Git using `.gitignore`.
- Never share or upload your personal API keys to GitHub.


---

## 🚀 Future Improvements

- Add user authentication.
- Support multiple AI models.
- Improve chat interface and user experience.
- Add cloud-based chat history storage.
- Deploy the application online.