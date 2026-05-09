@echo off
powershell -NoExit -Command "& { .\venv\Scripts\Activate.ps1; uvicorn app.main:app --reload }"