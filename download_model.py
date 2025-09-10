"""
Download DialoGPT-small model for offline use
This script downloads the model and tokenizer to a local directory
"""

import os
from transformers import AutoModelForCausalLM, AutoTokenizer
from huggingface_hub import snapshot_download

def download_dialogpt_model():
    """Download DialoGPT-small model and tokenizer for offline use"""
    
    model_name = "microsoft/DialoGPT-small"
    local_model_path = "./models/DialoGPT-small"
    
    # Create models directory if it doesn't exist
    os.makedirs(local_model_path, exist_ok=True)
    
    print("Downloading DialoGPT-small model...")
    print("This may take a few minutes depending on your internet connection.")
    
    try:
        # Download the complete model repository
        print("Downloading model files...")
        snapshot_download(
            repo_id=model_name,
            local_dir=local_model_path,
            local_dir_use_symlinks=False
        )
        
        # Test loading the model to ensure it's working
        print("Testing model loading...")
        tokenizer = AutoTokenizer.from_pretrained(local_model_path)
        model = AutoModelForCausalLM.from_pretrained(local_model_path)
        
        print(f"✅ Successfully downloaded DialoGPT-small model to: {local_model_path}")
        print(f"Model parameters: {model.num_parameters():,}")
        print("The model is now ready for offline use!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error downloading model: {str(e)}")
        return False

if __name__ == "__main__":
    download_dialogpt_model()
