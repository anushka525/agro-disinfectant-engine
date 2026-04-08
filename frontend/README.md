# SSKM Frontend (React)

Frontend UI for Module 2 expert recommendations.

## Features
- Manual intake form for Module 1 output and field details
- Calls Module 2 API at `POST /module2/recommend`
- Displays recommendation summary and full structured JSON

## Run
1. Start Flask backend from project root:

```bash
python app.py
```

2. Start frontend:

```bash
npm run dev
```

3. Open `http://localhost:5173`

## API base URL
- By default, frontend uses Vite proxy (`/module2` -> `http://127.0.0.1:5000`).
- Optional override with `VITE_API_BASE_URL` in `.env`.
