# Import packages
import streamlit as st
from dotenv import load_dotenv
import os
import openai

# load environment variables
load_dotenv()

# Set OpenAI API key
client=openai.OpenAI()

st.title("Hello AI")
st.write("This is my first streamlit app")

response = client.responses.create(
    model="gpt-5-mini",
    input="explain generative AI in one sen"
)

st.write(response.output_text)

