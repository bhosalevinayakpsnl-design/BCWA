# Boisar Welfare Chemist Association (BCWA) Portal 🏥

An enterprise-grade document management, pharmacist tracking, compliance scoring, and license renewal portal for the Boisar Welfare Chemist Association (BCWA), powered by **Firebase Hosting**, **Firebase Firestore**, **Firebase Storage**, and **Firebase Cloud Functions**.

---

## 🚀 Quick Start Local Setup (< 5 Minutes)

### 1. Prerequisites
- Python 3.11+
- Firebase CLI (`firebase-tools`)

### 2. Clone Repository & Setup Virtual Environment
```bash
git clone https://github.com/bhosalevinayakpsnl-design/BCWA.git
cd BCWA

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env.development`:
```bash
cp .env.example .env.development
```

Configure your **Firebase credentials** (Project ID: `bcwa-233d5`):
```env
FLASK_ENV=development
DEBUG=True
PORT=5000
FLASK_SECRET_KEY=bcwa_portal_dev_secret_key_2026

FIREBASE_PROJECT_ID=bcwa-233d5
FIREBASE_STORAGE_BUCKET=bcwa-233d5.firebasestorage.app
```

### 5. Run Local Server
```bash
python app.py
```

Open your browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)** or **[http://localhost:5000](http://localhost:5000)**

---

## 🛠️ Local Development Features

- **⚡ Live Code Auto-Reload**: Modifying Python, HTML, or CSS files automatically triggers instant reloads.
- **🔍 Debug Console**: Full un-truncated logging for troubleshooting.
- **🔥 Live Firebase Sync**: Uploads documents to Firebase Storage and syncs Firestore database changes in real-time.

---

## 🔒 Security & Infrastructure

| Feature | Development (`localhost`) | Production (`Firebase Hosting`) |
| :--- | :--- | :--- |
| **`FLASK_ENV`** | `development` | `production` |
| **`DEBUG`** | `True` | `False` |
| **Hosting** | Local Flask Server | Firebase Hosting (`https://bcwa-233d5.web.app`) |
| **Database** | Firebase Firestore (`bcwa-233d5`) | Firebase Firestore (`bcwa-233d5`) |
| **Storage** | Firebase Storage | Firebase Storage |

---

## 🌐 Deploying to Production (Firebase Hosting)

Production deployment is fully automated on push to `main` via Firebase App Hosting & GitHub Actions, or manually via:

```bash
python build_public.py
firebase deploy --only hosting
```
