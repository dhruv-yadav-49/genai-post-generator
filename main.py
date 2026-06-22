import os
import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

# Page configuration
st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="✍️",
    layout="wide"
)

length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]

def main():
    st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/c/ca/LinkedIn_logo_initials.png", width=50)
    st.sidebar.title("Configuration")

    # API Key Handling
    env_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or ""
    if "gemini_api_key" not in st.session_state:
        st.session_state["gemini_api_key"] = env_key

    user_key = st.sidebar.text_input(
        "Enter Gemini API Key:",
        type="password",
        value=st.session_state["gemini_api_key"],
        help="Get an API key from Google AI Studio (https://aistudio.google.com/)"
    )

    if user_key:
        st.session_state["gemini_api_key"] = user_key
        os.environ["GEMINI_API_KEY"] = user_key
        os.environ["GOOGLE_API_KEY"] = user_key

    st.subheader("LinkedIn Post Generator: Your Personal AI Content Creator")

    col1, col2, col3 = st.columns(3)

    try:
        fs = FewShotPosts()
    except Exception as e:
        st.error(f"Error loading posts: {e}")
        return

    tags = fs.get_tags()
    with col1:
        selected_tag = st.selectbox("Topic", options=tags)
    with col2:
        selected_length = st.selectbox("Length", options=length_options)
    with col3:
        selected_language = st.selectbox("Language", options=language_options)

    if st.button("Generate"):
        post = generate_post(selected_length, selected_language, selected_tag)
        st.write(post)

if __name__ == "__main__":
    main()