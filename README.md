# ✍️ LinkedIn GenAI Post Generator

A premium, highly interactive Streamlit application that generates high-performing LinkedIn posts using the Google Gemini API. The app features customizable settings, a realistic live LinkedIn desktop feed preview, an AI copy coach, and alternative hook ideas.

## ✨ Features

- **Customized Post Styling:**
  - **Tone Options:** Thought Leadership, Storytelling/Anecdote, Educational Listicles, Relatable/Casual, Bold/Opinionated, and Promotional/Product Launch.
  - **Length Control:** Choose between Short & Punchy, Standard Post, or Detailed Deep Dive.
  - **Custom CTAs:** Easily add conversational CTAs (e.g., "Link in comments", "DM me", or engaging questions).
- **👁️ Live LinkedIn Feed Preview:** A pixel-perfect simulation of how your generated post will look on the desktop LinkedIn feed, including reactions, stats, and action buttons.
- **📈 AI Content Coach:** Get instant ratings (1-10) for your **Hook Strength**, **Readability**, and **Engagement**, along with 2 specific suggestions for improvement.
- **💡 Hook Variation Generator:** Generate 3 alternative opening hooks (Curiosity/Question, Bold/Contrarian, and Data/Metric) to test which one works best and suitable.

## 🛠️ Tech Stack

- **Frontend/Backend:** Streamlit (Python)
- **GenAI Model:** Google Gemini (`gemini-1.5-flash`)
- **Styling:** Custom CSS/HTML injected within Streamlit

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/dhruv-yadav-49/genai-post-generator.git
cd genai-post-generator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up your Gemini API Key
Create a `.env` file in the root directory (you can copy [.env.template](.env.template)):
```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```
> *Alternatively, you can paste the API key directly inside the sidebar input field when the app is running.*

### 4. Run the application
```bash
streamlit run app.py
```
Open your browser and navigate to `http://localhost:8501`.

---

## 📄 License
This project is licensed under the MIT License. Feel free to use and modify it!
