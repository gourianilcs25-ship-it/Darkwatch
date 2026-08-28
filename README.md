# DarkWatch

DarkWatch is a Dark Web Monitoring Simulator and Cyber Threat Intelligence Dashboard for educational and research use.

Folders:
- `Frontend/` - React + Tailwind UI
- `Backend/` - Flask API with JWT and SQLite
- `Datasets/` - Sample CSV datasets
- `Reports/` - Generated PDF reports

Quick start (development):

Backend:
```bash
cd Backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=app.py
flask db upgrade
flask run
```

Frontend:
```bash
cd Frontend
npm install
npm start
```

See `Backend/README.md` and `Frontend/README.md` for full setup.
