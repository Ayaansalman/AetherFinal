# Running Aether on a fresh Windows laptop

This repository is private. It includes `aether-backend/.env` (Gemini API key),
the SQLite database (`aether-backend/data/app.db`: accounts and published games)
and the generated game files (`aether-backend/artifacts/`), so Explore and saved
games work straight away. Do not make the repository public.

Requirements: Git, Python 3.11, Node.js 18+.

## 1. Get the code

```powershell
git clone https://github.com/Ayaansalman/AetherFinal.git
cd AetherFinal
```

## 2. Backend (port 8000)

```powershell
cd aether-backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Leave this window open. Check http://127.0.0.1:8000/ shows "AETHER Backend API is running".

If PowerShell refuses to run `Activate.ps1`, skip activation and use
`.\venv\Scripts\python.exe` in place of `python` for the commands above.

## 3. Frontend (port 5173)

In a second window:

```powershell
cd aether-frontend
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

Open http://127.0.0.1:5173/

## Notes

- Generation runs one game at a time by default. To build several at once for a
  batch, start the backend with `$env:AETHER_WORKERS='2'` set first.
- Browser QA uses the Chromium installed by `playwright install chromium`.
