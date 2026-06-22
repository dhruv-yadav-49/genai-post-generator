import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

class LazyLLM:
    def __getattr__(self, name):
        # Retrieve the API key dynamically on access (e.g. when invoke is called)
        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError(
                "Gemini API Key is missing. Please set GEMINI_API_KEY in a .env file "
                "or enter it in the Streamlit sidebar input."
            )
        
        # Initialize and return the actual LLM instance
        actual_llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=api_key,
            temperature=0.7
        )
        return getattr(actual_llm, name)

# Expose as a single global instance that resolves lazily
llm = LazyLLM()

