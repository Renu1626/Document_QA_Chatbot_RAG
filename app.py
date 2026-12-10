import streamlit as st
import tempfile
import os

from dotenv import load_dotenv
from google import genai

from document_loader import load_and_split_pdf
from vector_store import search_documents

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Document Q&A Chatbot",
    page_icon="📄"
)

st.title("📄 Document Q&A Chatbot with RAG")
st.write("Upload a PDF and ask questions using Gemini AI.")

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:
    if st.button("Process Document"):
        pdf_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                pdf_path = temp_file.name

            with st.spinner("Processing PDF..."):
                chunks = load_and_split_pdf(pdf_path)

            if chunks:
                st.session_state.chunks = chunks
                st.success("Document processed successfully!")
            else:
                st.warning("No readable text found in this PDF.")

        except Exception as error:
            st.error(f"PDF Error: {error}")

        finally:
            if pdf_path and os.path.exists(pdf_path):
                os.remove(pdf_path)

if "chunks" in st.session_state:
    st.subheader("Ask your question")

    question = st.text_input("Enter your question:")

    if st.button("Get AI Answer"):
        if not API_KEY:
            st.error("Gemini API key not found. Check your .env file.")

        elif question.strip():
            try:
                results = search_documents(
                    st.session_state.chunks,
                    question,
                    top_k=3
                )

                if results:
                    context = "\n\n".join(
                        [
                            f"Page {item['page']}: {item['text']}"
                            for item in results
                        ]
                    )

                    client = genai.Client(api_key=API_KEY)

                    prompt = f"""
                    You are a helpful document question-answering assistant.

                    Answer the user's question using only the
                    information in the provided document context.

                    If the answer is not available in the context,
                    clearly say that it was not found in the document.

                    Document Context:
                    {context}

                    User Question:
                    {question}

                    Give a clear and simple answer.
                    Mention the relevant page number.
                    """

                    with st.spinner("Gemini is generating your answer..."):
                        response = client.models.generate_content(
                            model="gemini-3.8-flash",
                            contents=prompt
                        )

                    st.subheader("AI Generated Answer")
                    st.write(response.text)

                    st.caption(
                        "Source pages: " +
                        ", ".join(
                            str(item["page"]) for item in results
                        )
                    )

                else:
                    st.warning("No relevant information found in the PDF.")

            except Exception as error:
                st.error(f"Gemini Error: {error}")

        else:
            st.warning("Please enter a question.")