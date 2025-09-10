# Contributing to DialoGPT Streamlit Chatbot

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues

Before creating an issue, please:
1. Search existing issues to avoid duplicates
2. Use the issue templates when available
3. Provide detailed information about your environment
4. Include steps to reproduce the problem
5. Add relevant error messages and logs

### Suggesting Features

We welcome feature suggestions! Please:
1. Check if the feature has already been requested
2. Clearly describe the feature and its benefits
3. Provide use cases and examples
4. Consider the scope and complexity

### Code Contributions

1. **Fork the repository**
2. **Create a feature branch** from `main`
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** following our coding standards
4. **Test your changes** thoroughly
5. **Commit with clear messages**
6. **Push to your fork**
7. **Create a Pull Request**

## 🛠️ Development Setup

### Prerequisites

- Python 3.8+
- Git
- 4GB+ RAM for model testing

### Setup Steps

```bash
# 1. Fork and clone the repository
git clone https://github.com/yourusername/DialoGPT-streamlit-chatbot.git
cd DialoGPT-streamlit-chatbot

# 2. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download model for testing
python download_model.py

# 5. Run tests
python test_chatbot.py

# 6. Start development server
streamlit run app.py
```

## 📝 Coding Standards

### Python Code Style

- Follow [PEP 8](https://pep8.org/) style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep lines under 100 characters when possible
- Use type hints where appropriate

### Code Organization

```python
"""
Module docstring explaining the purpose
"""

import standard_library_modules
import third_party_modules
import local_modules


class MyClass:
    """Class docstring"""
    
    def __init__(self):
        """Constructor docstring"""
        pass
    
    def my_method(self, param: str) -> str:
        """Method docstring with parameters and return type"""
        return param.upper()


def my_function(param: str) -> str:
    """Function docstring"""
    return param.lower()
```

### Documentation

- Update README.md for significant changes
- Add docstrings to new functions/classes
- Comment complex logic
- Update requirements.txt if adding dependencies

## 🧪 Testing Guidelines

### Manual Testing

Before submitting:
1. Test the basic chat functionality
2. Verify UI elements work correctly
3. Test with different input lengths
4. Check responsiveness on different screen sizes
5. Verify model loading and generation

### Test Script

Always run the test script:
```bash
python test_chatbot.py
```

### Performance Testing

Consider testing:
- Response time with long conversations
- Memory usage over extended sessions
- Behavior with very long inputs
- Edge cases and error handling

## 📋 Pull Request Guidelines

### Before Submitting

- [ ] Code follows project style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] Commit messages are clear and descriptive
- [ ] No unnecessary files are included

### PR Description

Include:
- **Summary**: Brief description of changes
- **Motivation**: Why this change is needed
- **Changes**: List of specific modifications
- **Testing**: How you tested the changes
- **Screenshots**: For UI changes

### Example PR Template

```markdown
## Summary
Brief description of what this PR does.

## Motivation
Explain why this change is needed.

## Changes
- Added new feature X
- Fixed bug Y
- Updated documentation Z

## Testing
- [ ] Manual testing completed
- [ ] Test script passes
- [ ] UI tested on multiple browsers

## Screenshots
(If applicable)
```

## 🐛 Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g. Windows 10]
- Python version: [e.g. 3.9.7]
- Browser: [e.g. Chrome 96]
- Streamlit version: [e.g. 1.25.0]

**Additional context**
Any other context about the problem.
```

## 💡 Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of what the problem is.

**Describe the solution you'd like**
A clear description of what you want to happen.

**Describe alternatives you've considered**
Other solutions you've thought about.

**Additional context**
Any other context or screenshots about the feature request.
```

## 🎯 Areas for Contribution

We especially welcome contributions in these areas:

### 🔧 Core Features
- Performance optimizations
- Memory usage improvements
- Error handling enhancements
- Cross-platform compatibility

### 🎨 UI/UX Improvements
- Better responsive design
- Accessibility features
- Theme customization
- Mobile optimization

### 📚 Documentation
- Tutorial improvements
- API documentation
- Usage examples
- Video guides

### 🧪 Testing
- Unit tests
- Integration tests
- Performance benchmarks
- Cross-browser testing

### 🌐 Internationalization
- Multi-language support
- RTL language support
- Locale-specific formatting

## 🚀 Release Process

1. **Version Bumping**: Update version numbers in relevant files
2. **Changelog**: Update CHANGELOG.md with new features and fixes
3. **Testing**: Comprehensive testing on multiple platforms
4. **Documentation**: Update README and other docs
5. **Tagging**: Create git tag for the release
6. **Release Notes**: Write clear release notes

## 🤔 Questions?

If you have questions about contributing:

1. Check existing documentation
2. Search closed issues and PRs
3. Ask in GitHub Discussions (if enabled)
4. Create an issue with the "question" label

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Documentation**: Check README.md and other docs
- **Code Review**: We'll provide feedback on PRs

## 🎉 Recognition

Contributors will be:
- Listed in the project contributors
- Mentioned in release notes for significant contributions
- Given credit in documentation updates

Thank you for contributing to the DialoGPT Streamlit Chatbot project! 🙏
