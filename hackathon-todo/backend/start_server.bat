@echo off
REM Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else (
    echo Warning: venv not found, assuming dependencies are installed globally
)

REM Install dependencies
pip install -r requirements.txt

REM Create database tables and start the server
python start_server.py