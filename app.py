import streamlit as st
from workflow import graph
from utils.pdf_generator import generate_pdf

st.set_page_config(
    page_title="AI Health Report Analyzer",
    page_icon="🩺",
    layout="wide"
)
# ==========================
# Sidebar
# ==========================

with st.sidebar:

    st.title("🩺 AI Health")

    st.markdown("---")

    st.subheader("About")

    st.write("""
Upload a blood test report and receive an AI-powered explanation of your health report.
""")

    st.markdown("---")

    st.subheader("Technology")

    st.write("""
🧠 Groq Llama 3.3

🔄 LangGraph

📄 PyMuPDF

🎨 Streamlit
""")

    st.markdown("---")

    st.success("🌍 SDG 3\n\nGood Health & Well-being")

    st.markdown("---")

    st.caption("IBM SkillsBuild Project")

st.title("🩺 AI Health Report Analyzer")

st.markdown("""
### Understand Your Medical Reports in Seconds

Upload your blood test report and receive:

- ✅ AI-powered health analysis
- ✅ Easy-to-understand explanations
- ✅ Lifestyle recommendations
- ✅ Health risk assessment
""")

st.subheader("📄 Upload Your Report")

uploaded_file = st.file_uploader(
    "Choose a Blood Test Report (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Analyze Report"):

        with st.spinner("🤖 AI is analyzing your health report..."):

            state = {
                "pdf_file": uploaded_file,
                "extracted_text": "",
                "analysis": "",
                "recommendations": ""
            }

            result = graph.invoke(state)

        st.success("✅ Analysis Completed Successfully!")

        st.divider()

        st.subheader("🩺 AI Health Analysis")

        with st.container(border=True):
            st.markdown(result["analysis"])

        pdf_file = generate_pdf(result["analysis"])

        with open(pdf_file, "rb") as file:
            st.download_button(
                label="📥 Download AI Health Report",
                data=file,
                file_name="AI_Health_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )    