"""
DialoGPT Model Handler
Handles loading and text generation for the DialoGPT-small model
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import os

class DialoGPTChatbot:
    def __init__(self, model_path="./models/DialoGPT-small"):
        """Initialize the DialoGPT chatbot with local model"""
        self.model_path = model_path
        self.tokenizer = None
        self.model = None
        self.chat_history_ids = None
        
    def load_model(self):
        """Load the DialoGPT model and tokenizer"""
        try:
            print("Loading DialoGPT model...")
            
            # Check if model exists locally
            if not os.path.exists(self.model_path):
                raise FileNotFoundError(f"Model not found at {self.model_path}. Please run download_model.py first.")
            
            # Load tokenizer and model
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_path)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_path)
            
            # Add padding token if it doesn't exist
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token
            
            print("✅ Model loaded successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Error loading model: {str(e)}")
            return False
    
    def generate_response(self, user_input, max_length=1000, num_return_sequences=1, temperature=0.7, do_sample=True):
        """Generate a response to user input"""
        if self.model is None or self.tokenizer is None:
            return "Error: Model not loaded. Please load the model first."
        
        try:
            # Encode the new user input, add the eos_token and return a tensor in Pytorch
            new_user_input_ids = self.tokenizer.encode(
                user_input + self.tokenizer.eos_token, 
                return_tensors='pt'
            )
            
            # Append the new user input tokens to the chat history
            bot_input_ids = torch.cat([self.chat_history_ids, new_user_input_ids], dim=-1) if self.chat_history_ids is not None else new_user_input_ids
            
            # Generate a response while limiting the total chat history to max_length tokens
            with torch.no_grad():
                self.chat_history_ids = self.model.generate(
                    bot_input_ids, 
                    max_length=max_length,
                    num_return_sequences=num_return_sequences,
                    temperature=temperature,
                    do_sample=do_sample,
                    pad_token_id=self.tokenizer.eos_token_id,
                    no_repeat_ngram_size=3,
                    early_stopping=True
                )
            
            # Pretty print last output tokens from bot
            response = self.tokenizer.decode(
                self.chat_history_ids[:, bot_input_ids.shape[-1]:][0], 
                skip_special_tokens=True
            )
            
            return response.strip()
            
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def reset_conversation(self):
        """Reset the conversation history"""
        self.chat_history_ids = None
        
    def get_model_info(self):
        """Get information about the loaded model"""
        if self.model is None:
            return "Model not loaded"
        
        return {
            "model_path": self.model_path,
            "parameters": f"{self.model.num_parameters():,}",
            "vocab_size": self.tokenizer.vocab_size if self.tokenizer else "Unknown"
        }
