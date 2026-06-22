import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import re

# Load environment variables from .env file if it exists
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="LinkedIn GenAI Post Generator",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)
