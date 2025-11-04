from llama_cpp import Llama
import os

MODEL_PATH = "pdfs/phi-2.Q4_K_M.gguf"

def test_model_load():
    try:
        print(f"Checking if model exists at {MODEL_PATH}...")
        if not os.path.exists(MODEL_PATH):
            print(f"Error: Model file not found at {MODEL_PATH}")
            return False
            
        print("Loading model with minimal parameters...")
        llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=512,        # Reduced context
            n_batch=1,        # Minimal batch size
            n_threads=4,      # Reduced threads
            n_gpu_layers=0    # CPU only
        )
        print("Model loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

if __name__ == "__main__":
    test_model_load() 