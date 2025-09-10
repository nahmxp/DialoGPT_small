# 🤖 DialoGPT Streamlit Chatbot

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25%2B-red.svg)](https://streamlit.io)
[![Transformers](https://img.shields.io/badge/Transformers-4.30%2B-orange.svg)](https://huggingface.co/transformers)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A conversational AI chatbot using Microsoft's DialoGPT-small model with a beautiful Streamlit interface. This project runs completely offline once the model is downloaded, making it perfect for privacy-conscious applications or environments with limited internet connectivity.

## 🌟 Features

- 🤖 **Offline Operation**: Runs completely offline after initial model download
- 💬 **Interactive Chat Interface**: Beautiful, modern Streamlit-based chat UI
- ⚙️ **Customizable Settings**: Adjust temperature, max length, and other generation parameters
- 🗑️ **Conversation Management**: Clear chat history and reset conversations easily
- 💡 **Example Prompts**: Quick-start conversation examples
- 📊 **Model Information**: Real-time display of model statistics and parameters
- 🎨 **Modern UI**: Clean, responsive design with message bubbles and proper styling
- 🔧 **Easy Setup**: Simple installation and launch process

## 📸 Screenshots

The application features a clean, modern interface with:
- Left sidebar for settings and controls
- Main chat area with styled message bubbles
- Input field with send button
- Real-time model status and information

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- 4GB+ RAM recommended
- ~1GB disk space for model files

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/DialoGPT-streamlit-chatbot.git
   cd DialoGPT-streamlit-chatbot
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download the model**
   ```bash
   python download_model.py
   ```
   This will download the DialoGPT-small model (~850MB) to the `./models/DialoGPT-small/` directory.

5. **Run the chatbot**
   ```bash
   streamlit run app.py
   ```
   
   Or on Windows, simply double-click `start_chatbot.bat`

6. **Open your browser** to `http://localhost:8501`

## 📁 Project Structure

```
DialoGPT_small/
├── 📄 app.py                    # Main Streamlit application
├── 🔧 dialogpt_handler.py       # DialoGPT model wrapper class
├── ⬇️ download_model.py          # Script to download the model
├── 🧪 test_chatbot.py           # Test script to verify functionality
├── 📋 requirements.txt          # Python dependencies
├── 🚀 start_chatbot.bat         # Windows launch script
├── 📚 README.md                 # This documentation
├── 🚫 .gitignore               # Git ignore patterns
├── 📁 models/                   # Downloaded model directory
│   └── 📁 DialoGPT-small/       # DialoGPT model files
└── 📁 .venv/                    # Virtual environment (if created)
```

## 💻 Usage Guide

### Starting a Conversation

1. **Launch the application** using one of the methods above
2. **Type your message** in the input field at the bottom
3. **Press Enter** or click the "Send 📤" button
4. **Wait for the response** - DialoGPT will generate a reply
5. **Continue the conversation** - the model maintains context

### Customizing Settings

Use the sidebar to adjust:

- **Max Response Length** (100-2000 tokens): Controls how long responses can be
- **Temperature** (0.1-2.0): Adjusts creativity
  - Lower values (0.1-0.7): More focused, coherent responses
  - Higher values (0.8-2.0): More creative, varied responses

### Managing Conversations

- **Clear Chat History**: Click the "🗑️ Clear Chat History" button to start fresh
- **Try Examples**: Use the example prompts in the sidebar for quick testing
- **Model Info**: View real-time model statistics and parameters

## 🔧 Advanced Configuration

### Model Parameters

The DialoGPT model can be fine-tuned with these parameters in `dialogpt_handler.py`:

```python
response = chatbot.generate_response(
    user_input,
    max_length=1000,        # Maximum total conversation length
    temperature=0.7,        # Randomness (0.1-2.0)
    do_sample=True,         # Enable sampling
    num_return_sequences=1, # Number of responses to generate
)
```

### Custom Styling

Modify the CSS in `app.py` to customize the appearance:

- Message bubble colors and styling
- Sidebar appearance
- Input field design
- Typography and spacing

### Environment Variables

You can set these environment variables for additional configuration:

```bash
TRANSFORMERS_CACHE=./cache     # Custom cache directory
TOKENIZERS_PARALLELISM=false   # Disable tokenizer warnings
```

## 🧪 Testing

Run the test script to verify everything is working:

```bash
python test_chatbot.py
```

This will:
- Load the model
- Display model information
- Run sample conversations
- Verify the model is responding correctly

## 📊 Model Information

- **Model**: Microsoft DialoGPT-small
- **Parameters**: 124,439,808 (117M)
- **Vocabulary Size**: 50,257 tokens
- **Download Size**: ~850MB
- **Memory Usage**: ~2-4GB RAM during inference
- **Source**: [Hugging Face Model Hub](https://huggingface.co/microsoft/DialoGPT-small)

## 🛠️ Troubleshooting

### Common Issues

**Model not loading**
- Ensure you've run `python download_model.py` successfully
- Check that `./models/DialoGPT-small/` directory exists and contains files
- Verify you have sufficient disk space (~1GB)

**Performance issues**
- The model runs on CPU by default
- For faster responses, install PyTorch with CUDA support
- Reduce `max_length` parameter for faster generation
- Close other memory-intensive applications

**Memory issues**
- Ensure you have at least 4GB available RAM
- Try reducing the `max_length` parameter
- Restart the application if memory usage grows over time

**Input field issues**
- If the input repeats, refresh the browser page
- Clear browser cache if styling appears broken
- Ensure JavaScript is enabled in your browser

### Error Messages

**"Model not found"**
```bash
# Re-download the model
python download_model.py
```

**"Port already in use"**
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

**"CUDA out of memory"**
- The model will automatically fall back to CPU
- Reduce batch size or max_length if needed

## 🚀 Deployment

### Local Network Access

To make the chatbot accessible on your local network:

```bash
streamlit run app.py --server.address 0.0.0.0
```

### Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python download_model.py

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

### Cloud Deployment

For cloud deployment, consider:
- The model files are large (~850MB)
- Memory requirements (4GB+ RAM)
- CPU vs GPU instance types
- Storage for model persistence

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit your changes** (`git commit -m 'Add amazing feature'`)
4. **Push to the branch** (`git push origin feature/amazing-feature`)
5. **Open a Pull Request**

### Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/DialoGPT-streamlit-chatbot.git
cd DialoGPT-streamlit-chatbot

# Create development environment
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # if you create this for dev tools

# Run tests
python test_chatbot.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Microsoft** for the DialoGPT model
- **Hugging Face** for the Transformers library and model hosting
- **Streamlit** for the amazing web framework
- **The open-source community** for making this possible

## 📚 References

- [DialoGPT Paper](https://arxiv.org/abs/1911.00536)
- [Hugging Face DialoGPT](https://huggingface.co/microsoft/DialoGPT-small)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Transformers Documentation](https://huggingface.co/docs/transformers)

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Search existing [GitHub Issues](https://github.com/yourusername/DialoGPT-streamlit-chatbot/issues)
3. Create a new issue with detailed information about your problem
4. Include your system information, error messages, and steps to reproduce

---

<div align="center">

**🤖 Happy Chatting with DialoGPT! 🎉**

Made with ❤️ using DialoGPT, Streamlit, and Python

</div>
