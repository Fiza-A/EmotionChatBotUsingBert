Set-Location "C:\Users\AMAN ARIF\OneDrive\Documents\New project"

$python = "C:\Users\AMAN ARIF\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
$log = "C:\Users\AMAN ARIF\OneDrive\Documents\New project\streamlit.server.log"

& $python -m streamlit run app.py --server.port 8501 --server.address localhost --server.headless true *> $log
