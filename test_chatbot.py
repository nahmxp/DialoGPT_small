"""
Simple test script for the DialoGPT chatbot
Run this to verify the model is working correctly
"""

from dialogpt_handler import DialoGPTChatbot

def test_chatbot():
    """Test the DialoGPT chatbot functionality"""
    print("🤖 Testing DialoGPT Chatbot...")
    print("=" * 50)
    
    # Initialize chatbot
    chatbot = DialoGPTChatbot()
    
    # Load model
    if not chatbot.load_model():
        print("❌ Failed to load model!")
        return False
    
    # Display model info
    model_info = chatbot.get_model_info()
    print(f"📊 Model Information:")
    print(f"   Path: {model_info['model_path']}")
    print(f"   Parameters: {model_info['parameters']}")
    print(f"   Vocabulary Size: {model_info['vocab_size']}")
    print()
    
    # Test conversations
    test_inputs = [
        "Hello! How are you?",
        "What's your favorite hobby?",
        "Tell me a joke",
        "What do you think about AI?",
        "Goodbye!"
    ]
    
    print("💬 Testing Conversations:")
    print("-" * 30)
    
    for i, user_input in enumerate(test_inputs, 1):
        print(f"\n[{i}] User: {user_input}")
        
        # Generate response
        response = chatbot.generate_response(user_input, max_length=500, temperature=0.7)
        print(f"    Bot: {response}")
    
    print("\n" + "=" * 50)
    print("✅ Test completed successfully!")
    return True

if __name__ == "__main__":
    test_chatbot()
