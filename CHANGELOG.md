# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project setup and documentation

## [1.0.0] - 2025-09-10

### Added
- 🤖 DialoGPT-small model integration with Hugging Face Transformers
- 💬 Streamlit-based chat interface with modern UI design
- ⚙️ Customizable generation parameters (temperature, max length)
- 🗑️ Conversation history management and reset functionality
- 💡 Example prompts for quick testing
- 📊 Real-time model information display
- 🔧 Automatic model downloading script
- 🧪 Test script for functionality verification
- 🚀 Windows batch file for easy launching
- 📚 Comprehensive documentation and setup guides
- 🎨 Custom CSS styling for chat bubbles and interface
- 🔒 Complete offline operation after initial setup
- 📝 MIT license and contribution guidelines

### Features
- **Offline Chat**: Complete offline operation with downloaded model
- **Interactive UI**: Modern chat interface with styled message bubbles
- **Model Management**: Automatic downloading and loading of DialoGPT-small
- **Customization**: Adjustable generation parameters via sidebar
- **Documentation**: Comprehensive README, contributing guide, and license
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Memory Efficient**: Optimized for systems with 4GB+ RAM

### Technical Details
- **Model**: Microsoft DialoGPT-small (124M parameters)
- **Framework**: Streamlit for web interface
- **ML Library**: PyTorch and Transformers
- **Size**: ~850MB model download
- **Requirements**: Python 3.8+, 4GB+ RAM

### Project Structure
```
DialoGPT_small/
├── app.py                    # Main Streamlit application
├── dialogpt_handler.py       # Model wrapper and generation logic
├── download_model.py         # Model download script
├── test_chatbot.py          # Testing and verification
├── start_chatbot.bat        # Windows launcher
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
├── LICENSE                 # MIT license
├── CONTRIBUTING.md         # Contribution guidelines
├── CHANGELOG.md           # This file
├── .gitignore            # Git ignore patterns
└── models/               # Downloaded model storage
```

---

## Version History Notes

### Versioning Strategy
- **Major.Minor.Patch** (e.g., 1.0.0)
- **Major**: Breaking changes or significant new features
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes, small improvements

### Release Types
- 🚀 **Major Release**: New major features or breaking changes
- ✨ **Minor Release**: New features and improvements
- 🐛 **Patch Release**: Bug fixes and small updates
- 🔒 **Security Release**: Security fixes and updates

### Change Categories
- **Added**: New features
- **Changed**: Changes in existing functionality
- **Deprecated**: Soon-to-be removed features
- **Removed**: Now removed features
- **Fixed**: Bug fixes
- **Security**: Security fixes
