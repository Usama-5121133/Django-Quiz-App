@echo off
echo.
echo  ========================================
echo   QuizForge - Setup ^& Run
echo  ========================================
echo.

echo [1/4] Installing dependencies...
pip install -r requirements.txt

echo.
echo [2/4] Running migrations...
python manage.py migrate

echo.
echo [3/4] Loading demo quizzes...
python seed_data.py

echo.
echo [4/4] Starting server...
echo.
echo  Open your browser at: http://127.0.0.1:8000
echo  Admin panel:          http://127.0.0.1:8000/admin
echo.
python manage.py runserver
