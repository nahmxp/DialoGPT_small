@echo off
echo Starting DialoGPT Streamlit Chatbot...
echo.
echo Opening your browser to http://localhost:8501
echo Press Ctrl+C to stop the application
echo.

cd /d "e:\NDEV\DialoGPT_small"
E:\NDEV\DialoGPT_small\.venv\Scripts\python.exe -m streamlit run app.py

pause
