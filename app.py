"""
DialoGPT Streamlit Chatbot Interface
A conversational AI chatbot using Microsoft's DialoGPT-small model
"""

import streamlit as st
import time
from dialogpt_handler import DialoGPTChatbot

# Page configuration
st.set_page_config(
    page_title="DialoGPT Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        color: #1f77b4;
    }
    .user-message {
        background-color: #007acc;
        color: white;
        padding: 0.75rem 1rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.5rem 0;
        margin-left: 20%;
        text-align: right;
    }
    .bot-message {
        background-color: #f1f3f4;
        color: #333;
        padding: 0.75rem 1rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.5rem 0;
        margin-right: 20%;
        border-left: 3px solid #ff6b6b;
    }
    .message-label {
        font-weight: bold;
        font-size: 0.85rem;
        margin-bottom: 0.25rem;
    }
    .user-label {
        color: #007acc;
        text-align: right;
    }
    .bot-label {
        color: #ff6b6b;
    }
    .stTextInput > div > div > input {
        border-radius: 20px;
        border: 2px solid #ddd;
    }
    .stTextInput > div > div > input:focus {
        border-color: #007acc;
        box-shadow: 0 0 0 0.2rem rgba(0, 122, 204, 0.25);
    }
    /* Hide Streamlit default elements */
    .stDeployButton {
        display: none;
    }
    #MainMenu {
        visibility: hidden;
    }
    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)

# Initialize the chatbot
@st.cache_resource
def load_chatbot():
    """Load the DialoGPT model (cached for performance)"""
    chatbot = DialoGPTChatbot()
    if chatbot.load_model():
        return chatbot
    else:
        return None

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chatbot" not in st.session_state:
    st.session_state.chatbot = load_chatbot()

# Sidebar
with st.sidebar:
    st.header("🤖 DialoGPT Settings")
    
    # Model information
    if st.session_state.chatbot:
        st.success("✅ Model loaded successfully!")
        model_info = st.session_state.chatbot.get_model_info()
        st.info(f"**Parameters:** {model_info['parameters']}")
        st.info(f"**Vocabulary Size:** {model_info['vocab_size']}")
    else:
        st.error("❌ Failed to load model")
        st.info("Make sure you've run `download_model.py` first")
    
    st.divider()
    
    # Generation parameters
    st.subheader("Generation Settings")
    max_length = st.slider("Max Response Length", 100, 2000, 1000, 50)
    temperature = st.slider("Temperature (Creativity)", 0.1, 2.0, 0.7, 0.1)
    
    st.divider()
    
    # Conversation controls
    st.subheader("Conversation Controls")
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        if st.session_state.chatbot:
            st.session_state.chatbot.reset_conversation()
        st.rerun()
    
    # Example prompts
    st.subheader("💡 Example Prompts")
    example_prompts = [
        "Hello! How are you today?",
        "What's your favorite hobby?",
        "Tell me a joke",
        "What do you think about technology?",
        "How's the weather?",
    ]
    
    for prompt in example_prompts:
        if st.button(f"💬 {prompt}", key=f"example_{hash(prompt)}", use_container_width=True):
            st.session_state.example_input = prompt

# Main chat interface
st.markdown('<h1 class="main-header">🤖 DialoGPT Chatbot</h1>', unsafe_allow_html=True)
st.markdown("*Powered by Microsoft's DialoGPT-small model running locally*")

# Check if model is loaded
if not st.session_state.chatbot:
    st.error("⚠️ **Model not loaded!**")
    st.info("Please make sure you have:")
    st.code("1. Run: python download_model.py\n2. Restart this application")
    st.stop()

# Display chat messages
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f'<div class="message-label user-label">You</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="user-message">{message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="message-label bot-label">🤖 DialoGPT</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="bot-message">{message["content"]}</div>', unsafe_allow_html=True)

# Chat input
st.divider()

# Initialize input state if not exists
if "input_key" not in st.session_state:
    st.session_state.input_key = 0

col1, col2 = st.columns([6, 1])

with col1:
    # Check for example input
    default_value = st.session_state.get("example_input", "")
    if default_value:
        del st.session_state.example_input
    
    user_input = st.text_input(
        "Type your message here...",
        value=default_value,
        placeholder="Ask me anything!",
        key=f"chat_input_{st.session_state.input_key}"
    )

with col2:
    send_button = st.button("Send 📤", use_container_width=True)

# Process user input
if (send_button and user_input.strip()) or (user_input.strip() and user_input != st.session_state.get("last_message", "")):
    # Store the current message to avoid re-processing
    st.session_state.last_message = user_input
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Show typing indicator
    with st.spinner("🤖 DialoGPT is thinking..."):
        # Generate response
        response = st.session_state.chatbot.generate_response(
            user_input,
            max_length=max_length,
            temperature=temperature
        )
    
    # Add bot response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Increment input key to clear the input field
    st.session_state.input_key += 1
    
    # Clear the last message to allow new input
    st.session_state.last_message = ""
    
    # Rerun to show new messages
    st.rerun()

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #666; padding: 20px;">
    <p>🤖 <strong>DialoGPT Chatbot</strong> | Running locally with Microsoft's DialoGPT-small model</p>
    <p><em>This model runs completely offline - no internet connection required!</em></p>
</div>
""", unsafe_allow_html=True)
