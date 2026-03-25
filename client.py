import streamlit as st
import requests

API_BASE_URL = "http://127.0.0.1:8000"


def call_groq(endpoint: str, topic: str, base_url: str = API_BASE_URL):
    url = f"{base_url}/{endpoint}"
    payload = {"topic": topic}
    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()


st.set_page_config(
    page_title="Groq Essay/Poem Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="auto",
)

st.markdown("""
<style>
body {
    color: #e6e7ff;
    background: linear-gradient(135deg, #2a2f4a 0%, #1b1f34 100%);
}
.stApp {
    background: linear-gradient(135deg, #1f2340 0%, #12172a 100%);
}
.card {
    background-color: rgba(23, 32, 57, 0.86);
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
}
</style>
""", unsafe_allow_html=True)

st.title("🎯 LangChain + Groq: Essay & Poem Generator")
st.write("Enter your topic below, choose essay or poem, and click Generate.")

with st.expander("📌 Instructions"):
    st.write(
        "Use the text box to set a creative topic, and generate either a 100-word essay or a 100-word poem. "
        "The backend is served by FastAPI and LangServe, satisfied by Groq's LLM."
    )

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input("Topic", value="The future of AI")

with col2:
    mode = st.selectbox("Type", ["essay", "poem"], index=0)

if st.button("Generate", key="generate_button"):
    if not topic.strip():
        st.error("Please enter a topic before generating.")
    else:
        with st.spinner(f"Generating a {mode} about '{topic}'..."):
            try:
                result = call_groq(mode, topic.strip())
                output_text = result.get("output")
                error_msg = result.get("error")
                
                if error_msg:
                    st.error(f"Backend error: {error_msg}")
                elif not output_text:
                    st.error("No output returned from API")
                else:
                    st.success("✅ Generation complete")

                    st.markdown("---")
                    st.subheader(f"Generated {mode.capitalize()}")
                    st.write(output_text)

                    c1, c2 = st.columns([3, 1])
                    with c1:
                        st.text_area("Generated Text", value=output_text, height=260)
                    with c2:
                        st.write(" ")
                        st.warning("Copy and save this text in your notes.")

            except requests.exceptions.RequestException as req_err:
                st.error(f"API request failed: {req_err}")
            except Exception as err:
                st.error(f"Unexpected error: {err}")

st.markdown("---")
st.caption("Powered by LangChain, Groq, FastAPI, and Streamlit")