# PBL0901 — Microservice Clone

Proyek ini adalah hasil *clone* dari `c006-microservice` untuk mendemonstrasikan arsitektur Microservice sederhana dengan API Gateway.

## Informasi Proyek
- **Framework:** **Python[1]** (Flask)
- **Library Tambahan:** Flask-RESTful, Requests, Peewee

## Cara Menjalankan

Anda akan membutuhkan 3 terminal untuk menjalankan proyek ini.

### 1. Menjalankan Site A (MS1)
```bash
cd pbl0901-microservice/SiteA
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python app.py
```
*(Server menyala di port 5051)*

### 2. Menjalankan Site B (MS2)
```bash
cd pbl0901-microservice/SiteB
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python app.py
```
*(Server menyala di port 5052)*

### 3. Menjalankan APPX (Gateway / Frontend)
```bash
cd pbl0901-microservice/APPX
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python app.py
```
*(Aplikasi menyala di port 5000)*

Setelah semua menyala, buka **http://localhost:5000** di browser Anda.