import streamlit as st
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.title("🌌 The MULTIVERSE OF CHATBOTS")

# --- FEATURE 1: Initialize Chat History ---
# This ensures the app remembers the conversation when it refreshes
if "messages" not in st.session_state:
    st.session_state.messages = []

# Persona Selector
personality = st.selectbox("Who do you want to talk to?", [
    "Virat Kohli", 
    "An angry Ravi Shastri", 
    "A crazy Ronaldo fan"
])

# --- FEATURE 2: Display Past Messages ---
# Renders the chat history on the screen beautifully
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- FEATURE 3: Native Chat Input ---
# st.chat_input looks much better than standard text_input for chatbots
if user_message := st.chat_input("Say something to the multiverse..."):
    
    # 1. Add user message to history and display it
    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.chat_message("user"):
        st.markdown(user_message)
        
    # 2. Define the System Instructions
    ai_instructions = f"You are acting as {personality}. Respond to the message sent by the user staying completely in character."
    
    with st.spinner(f"Connecting to {personality}..."):
        # 3. FIX: Send the user_message as contents, and instructions as config
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message, 
            config=types.GenerateContentConfig(
                system_instruction=ai_instructions,
            )
        )
        
        # 4. Display the AI's response and save it to history
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})