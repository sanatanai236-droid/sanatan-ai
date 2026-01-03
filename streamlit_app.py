import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(
    page_title="Sanatan AI",
    page_icon="🕉️",
    layout="centered"
)

st.title("🕉️ Sanatan AI")
st.subheader("Scripture-grounded wisdom from Sanatan Dharma")

st.markdown(
    """
Ask questions based on **Vedas, Upanishads, Gita, Puranas** and other sacred texts.
Answers are generated **only from scriptures**, not imagination.
"""
)

question = st.text_area(
    "Enter your question:",
    placeholder="What does Bhagavad Gita say about attachment?"
)

if st.button("Ask Sanatan AI"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Consulting the scriptures..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                if response.status_code == 200:
                    answer = response.json()["answer"]
                    st.markdown("### 📜 Answer")
                    st.write(answer)
                else:
                    st.error(f"API Error: {response.status_code}")

            except Exception as e:
                st.error(f"Connection error: {e}")

st.markdown("---")
st.caption("Sanatan AI • Grounded in Shastra • Built with devotion")
