@echo off
set "PYTHON=C:\Users\AMAN ARIF\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

"%PYTHON%" -m streamlit run app.py --server.port 8501 --server.address localhost
