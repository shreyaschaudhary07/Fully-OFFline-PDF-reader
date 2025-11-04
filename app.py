from flask import Flask, render_template, request, send_from_directory
import fitz  # PyMuPDF
from llama_cpp import Llama
import os

app = Flask(__name__)

# Constants
MODEL_PATH = "pdfs/tinyllama-1.1b-chat-v1.0.Q8_0.gguf"  # Using TinyLlama instead
PDF_PATH = "pdfs/pdf/Insider-Trading-Policy_11.04.2025.pdf"

# Global variables
llm = None
pdf_text = None

def initialize_model():
    """Initialize the language model"""
    global llm
    try:
        print("Loading model...")
        llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=512,        # Small context window
            n_batch=1,        # Minimal batch size
            n_threads=4       # Moderate number of threads
        )
        print("Model loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        return False

def load_pdf():
    """Load PDF content"""
    global pdf_text
    try:
        print("Loading PDF...")
        doc = fitz.open(PDF_PATH)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        pdf_text = text.strip()
        return True
    except Exception as e:
        print(f"Error loading PDF: {str(e)}")
        return False

def get_answer(question):
    """Generate answer from model"""
    try:
        # Initialize if needed
        global llm
        if llm is None and not initialize_model():
            return "Failed to initialize model. Please try again."

        # Load PDF if needed
        global pdf_text
        if pdf_text is None and not load_pdf():
            return "Failed to load document. Please try again."

        # Create simple prompt
        prompt = f"""Based on this text:
{pdf_text[:500]}...

Question: {question}
Answer (in 2-3 sentences):"""

        # Generate response with minimal parameters
        response = llm(
            prompt,
            max_tokens=100,
            temperature=0.5,
            stop=["Question:"]
        )
        
        return response['choices'][0]['text'].strip()
    except Exception as e:
        print(f"Error generating answer: {str(e)}")
        return f"An error occurred: {str(e)}"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        question = request.form.get('question', '').strip()
        if not question:
            return render_template('index.html', error="Please enter a question.")
        
        answer = get_answer(question)
        return render_template('index.html', question=question, answer=answer)
            
    return render_template('index.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
