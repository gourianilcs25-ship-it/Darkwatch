Installation Guide

1) Backend

```bash
cd Backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python seed.py
python app.py
```

2) Frontend

```bash
cd Frontend
npm install
npm start
```

By default the frontend expects the backend at `http://localhost:5000/api`.
