
# CogniStream Installation Guide

## Requirements
- Windows 10 or Windows 11
- Python 3.10 or higher
- VS Code
- Modern web browser

## Step 1: Open Project
Open CogniStream_New in VS Code.

## Step 2: Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

## Step 3: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

## Step 4: Start Backend

```powershell
python -m uvicorn backend.app.main:app --reload
```

## Step 5: Start Frontend

Open another terminal:

```powershell
cd frontend
python -m http.server 5500
```

## Step 6: Open Dashboard

http://127.0.0.1:5500

## API Documentation

http://127.0.0.1:8000/docs
