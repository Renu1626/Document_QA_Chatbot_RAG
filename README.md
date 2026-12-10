# Document Q&A Chatbot with RAG

## Project Description
This project is a Document Question Answering Chatbot.
Users can upload PDF documents and ask questions.
The application retrieves relevant document content
and uses Google Gemini AI to generate answers.

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- PyPDF
- Python-dotenv

## Features
- Upload PDF documents
- Extract text from PDF files
- Search relevant document content
- Generate AI-based answers
- Display source page numbers

## Project Structure
- app.py
- document_loader.py
- vector_store.py
- requirements.txt
- .env
- .gitignore

## Installation

Install dependencies:

python -m pip install -r requirements.txt

## Run the Application

python -m streamlit run app.py

## API Configuration
Add your Gemini API key to the .env file:

GEMINI_API_KEY=your_api_key

## Security
Never upload the .env file or API key to GitHub.