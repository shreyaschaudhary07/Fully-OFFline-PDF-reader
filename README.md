# Document Q&A System

A simple document question-answering system using Phi-2 model and Flask.

## Setup

1. Create a Python virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download the Phi-2 model:
- Download the quantized Phi-2 model (phi-2.Q4_K_M.gguf)
- Place it in the `pdfs` directory

4. Place your PDF documents:
- Create a directory: `pdfs/pdf`
- Place your PDF files in this directory

## Usage

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and go to: `http://localhost:5000`

3. Select PDF documents and ask questions about their content.

## Notes

- The system uses a simplified approach without embeddings
- Responses are generated using the Phi-2 model
- The interface is clean and responsive
- PDF text extraction is handled by PyMuPDF 