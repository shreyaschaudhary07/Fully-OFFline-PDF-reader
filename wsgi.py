import streamlit as st
from app import initialize_model, load_pdf, get_answer

st.set_page_config(page_title="Insider Trading Policy Q&A", layout="centered")
st.title("Insider Trading Policy Q&A")

# Load model and PDF once
if 'model_loaded' not in st.session_state:
    st.session_state['model_loaded'] = initialize_model()
if 'pdf_loaded' not in st.session_state:
    st.session_state['pdf_loaded'] = load_pdf()

st.write("Ask any question about the Insider Trading Policy PDF.")

question = st.text_area("Your question:", "")

if st.button("Get Answer"):
    if not question.strip():
        st.error("Please enter a question.")
    else:
        with st.spinner("Generating answer..."):
            answer = get_answer(question)
        st.markdown(f"**Answer:**\n{answer}") 