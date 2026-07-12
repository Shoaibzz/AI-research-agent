import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/research"

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Research Agent")
st.write("Research any topic using multiple AI agents.")

question = st.text_area(
    "Enter your research topic",
    height=120,
    placeholder="Example: Compare CrewAI and LangGraph"
)

if st.button("Generate Report", use_container_width=True):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        with st.spinner("Researching..."):

            response = requests.post(
                API_URL,
                json={"question": question}
            )

        if response.status_code == 200:

            data = response.json()

            st.success("Research Completed!")

            st.markdown(data["report"])

        else:

            st.error("Something went wrong.")
            
st.download_button(
    "Download Markdown",
    data=data["report"],
    file_name="research_report.md",
    mime="text/markdown"
) 