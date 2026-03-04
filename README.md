# EcoScan

EcoScan (An Information Technology-Based Waste Identification System) is a Django-based prototype for uploading images of waste and receiving classification results.

Flow: Login → Register → Upload → Result

Quick start

```bash
python -m venv venv
# Windows
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Uploaded files go to the `media/uploads/` directory.

Replace the placeholder classification in `wasteapp/views.py` with your ML model integration.
# An Information Technology-Based Waste Identification System

This is a basic Django project skeleton implementing a flow: Login → Register → Upload → Result.

Quick start

1. Create and activate a virtualenv

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run migrations and start server

```bash
python manage.py migrate
python manage.py runserver
```

4. Open http://127.0.0.1:8000/ and use the Login/Register flow, then Upload.

Notes

- Uploaded files are stored in the `media/uploads/` folder. Ensure `MEDIA_ROOT` is writable.
- `wasteapp/views.py` contains a placeholder classification result — replace with your model logic.
