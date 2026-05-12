# 🦷 Root Canal AI Analyzer

A full-stack web application that uses **Computer Vision (OpenCV)** + **Deep Learning (TensorFlow/Keras CNN)** to analyse dental X-rays and predict whether a tooth shows signs of:

- ✅ **Normal Tooth**
- ⚠️ **Infected Root**
- 🚨 **Root Canal Required**

Built with **React** (frontend), **Flask** (backend), and **PostgreSQL** or **SQLite** (database). Includes JWT authentication, drag-and-drop image upload, before/after image processing visualisation, downloadable PDF reports, and a dark/light theme.

---

## ✨ Features

| Area | Features |
|------|----------|
| Auth | JWT login/register, dentist + admin roles |
| Dashboard | Live stats, drag-and-drop X-ray upload, image preview |
| Image Processing | Grayscale → Gaussian blur → Histogram EQ → Canny edges → Otsu segmentation → bounding-box overlay |
| AI | Trainable Keras CNN (own architecture or MobileNetV2 transfer learning), saved as `.h5` |
| Result Page | Confidence bar, class probabilities, suggested diagnosis, before/after comparison |
| Reports | Per-prediction history, downloadable PDF reports |
| UI | Modern dental dashboard, sidebar nav, dark/light mode, fully responsive |

---

## 🗂️ Project Structure

```
root_canal_ai/
├── backend/
│   ├── app.py                 # Flask entry point
│   ├── config.py              # Loads .env
│   ├── requirements.txt
│   ├── .env.example
│   ├── models/
│   │   ├── database.py        # SQLAlchemy User + Prediction models
│   │   └── cnn_model.py       # CNN architecture
│   ├── routes/
│   │   ├── auth.py            # /api/auth/*
│   │   ├── prediction.py      # /api/upload-xray, /api/predict, /api/report/:id
│   │   └── history.py         # /api/history
│   ├── utils/
│   │   ├── image_processing.py  # OpenCV pipeline
│   │   ├── ai_predictor.py      # Loads + runs the CNN
│   │   └── report_generator.py  # PDF report
│   ├── scripts/
│   │   ├── init_db.py         # Create tables + demo users
│   │   └── train_model.py     # Train the CNN
│   ├── dataset/               # Put training images here
│   ├── test_images/           # Sample images to test
│   ├── uploads/               # Saved user uploads
│   └── processed/             # OpenCV-processed images
└── frontend/
    ├── package.json
    ├── public/index.html
    └── src/
        ├── App.js             # React Router
        ├── index.js
        ├── index.css          # Theme + globals
        ├── App.css            # Layout styles
        ├── context/AuthContext.js
        ├── services/api.js    # Axios + JWT
        ├── components/
        │   ├── Sidebar.js
        │   ├── PrivateRoute.js
        │   ├── UploadCard.js
        │   └── ResultCard.js
        └── pages/
            ├── Login.js
            ├── Register.js
            ├── Dashboard.js
            ├── Results.js
            ├── History.js
            └── About.js
```

---

## 🛠️ Prerequisites

Install these once on your machine:

| Tool | Version | Download |
|------|---------|----------|
| **Python** | 3.10 or 3.11 | https://www.python.org/downloads/ |
| **Node.js** | 18 or newer | https://nodejs.org/ |
| **Git** | latest | https://git-scm.com/ |
| **VS Code** | latest | https://code.visualstudio.com/ |
| **PostgreSQL** *(optional)* | 14+ | https://www.postgresql.org/download/ — only needed if you don't want to use SQLite |

> 💡 **Beginner tip:** stick with the default **SQLite** option (already configured). You can switch to PostgreSQL later by uncommenting the `DATABASE_URL` line in `.env`.

Recommended VS Code extensions:
- **Python** (Microsoft)
- **Pylance**
- **ES7+ React/Redux/React-Native snippets**
- **Prettier - Code formatter**

---

## 🚀 Step-by-Step Setup (You're New — Follow This Exactly)

### Step 1 — Open the project in VS Code

```bash
cd path/to/root_canal_ai
code .
```

You should see two folders: `backend/` and `frontend/`.

---

### Step 2 — Set up the backend (Flask + AI)

Open a terminal in VS Code (`Ctrl+\`` / `Cmd+\``) and run:

```bash
cd backend

# 1. Create a Python virtual environment
python -m venv venv

# 2. Activate it
#    Windows (PowerShell):
venv\Scripts\Activate.ps1
#    Windows (cmd):
venv\Scripts\activate.bat
#    macOS / Linux:
source venv/bin/activate

# 3. Install Python dependencies (this takes 2-5 minutes)
pip install -r requirements.txt

# 4. Create your local config file
#    Windows:
copy .env.example .env
#    macOS / Linux:
cp .env.example .env

# 5. Initialise the database + create demo users
python scripts/init_db.py
```

If everything worked you'll see:

```
[INIT] Created users:
  admin@rootcanal.ai / admin123  (role: admin)
  demo@rootcanal.ai  / demo123   (role: dentist)
```

Now start the API server:

```bash
python app.py
```

You should see:

```
* Running on http://0.0.0.0:5000
```

Visit http://localhost:5000 in your browser — you'll see a JSON response listing the API endpoints. ✅ Backend is alive.

---

### Step 3 — Set up the frontend (React)

Open a **second terminal** (so the backend keeps running) and run:

```bash
cd frontend

# 1. Install Node packages (this takes 2-5 minutes)
npm install

# 2. Start the React dev server
npm start
```

Your default browser will open http://localhost:3000 automatically.

Sign in with the demo account:
- **Email:** `demo@rootcanal.ai`
- **Password:** `demo123`

🎉 You're in.

---

### Step 4 — Run your first analysis

1. On the Dashboard, drag any dental X-ray image into the upload area (or click to browse).
2. Click **🔬 Analyze X-ray**.
3. Wait a few seconds — the OpenCV pipeline + AI prediction will run on the backend.
4. You'll see the result card with:
   - Predicted class + confidence bar
   - All class probabilities
   - Suggested diagnosis
   - Before / After image comparison
   - **Download PDF** button for the full report

The scan is also saved to your **History** page.

> 📌 **Note:** Until you train your own model (Step 5), the backend uses a deterministic fallback heuristic so the whole app still works end-to-end. Predictions will not be clinically meaningful yet.

---

### Step 5 *(optional)* — Train the AI on your own dataset

1. Download dental X-ray images and place them in:
   ```
   backend/dataset/normal/         <- healthy teeth
   backend/dataset/infected/       <- infected roots
   backend/dataset/root_canal/     <- teeth requiring RCT
   ```
   Public dataset sources are listed in `backend/dataset/README.md`.

2. Train the model (still inside `backend/` with venv active):
   ```bash
   # Lightweight CNN
   python scripts/train_model.py --epochs 25 --batch_size 16

   # Or use MobileNetV2 transfer learning (better accuracy)
   python scripts/train_model.py --epochs 25 --batch_size 16 --transfer
   ```

3. The trained model is saved as `backend/models/root_canal_cnn.h5` and the API automatically loads it on the next request.

---

### Step 6 *(optional)* — Use PostgreSQL instead of SQLite

1. Install PostgreSQL and create a database:
   ```sql
   CREATE DATABASE root_canal_ai;
   ```
2. Edit `backend/.env`:
   ```
   DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/root_canal_ai
   ```
3. Re-run `python scripts/init_db.py`.
4. Restart the backend.

---

## 🔌 API Documentation

Base URL: `http://localhost:5000/api`

All `/api/*` endpoints (except `/auth/login` and `/auth/register`) require a JWT in the header:
```
Authorization: Bearer <token>
```

### Authentication

| Method | Endpoint | Body | Returns |
|--------|----------|------|---------|
| POST | `/auth/register` | `{ name, email, password, role? }` | `{ token, user }` |
| POST | `/auth/login` | `{ email, password }` | `{ token, user }` |
| GET | `/auth/me` | — | `{ user }` |

### X-ray Analysis

| Method | Endpoint | Body | Returns |
|--------|----------|------|---------|
| POST | `/upload-xray` | `multipart/form-data` with field `image` | Full prediction object |
| POST | `/predict` | Same as above (alias) | Same |
| GET | `/report/:id` | — | One prediction |
| GET | `/report/:id/pdf` | — | PDF binary |

### History

| Method | Endpoint | Returns |
|--------|----------|---------|
| GET | `/history` | `{ history: [...] }` |
| DELETE | `/history/:id` | `{ message: "Deleted." }` |

### Sample prediction response

```json
{
  "id": 12,
  "user_id": 2,
  "original_filename": "abc123_xray.png",
  "original_path": "/static/uploads/abc123_xray.png",
  "processed_path": "/static/processed/abc123_xray_processed.png",
  "prediction": "Root Canal Required",
  "confidence": 87.42,
  "diagnosis": "Findings suggest the tooth may require root canal treatment...",
  "detected_area": "2 suspicious region(s): region@(140,98) size 60x90; ...",
  "probabilities": {
    "Normal Tooth": 6.21,
    "Infected Root": 6.37,
    "Root Canal Required": 87.42
  },
  "detected_boxes": [{"x": 140, "y": 98, "w": 60, "h": 90}],
  "created_at": "2024-05-07T11:20:00"
}
```

### Test with curl

```bash
# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"demo@rootcanal.ai","password":"demo123"}'

# Upload an X-ray (replace TOKEN and path)
curl -X POST http://localhost:5000/api/upload-xray \
  -H "Authorization: Bearer TOKEN" \
  -F "image=@./test_images/sample.png"
```

---

## 🧪 Image Processing Pipeline (OpenCV)

Every uploaded X-ray flows through this pipeline (`backend/utils/image_processing.py`):

1. Read & resize to 512×512
2. Convert BGR → grayscale
3. **Gaussian Blur** (5×5) — noise reduction
4. **Histogram Equalization** — contrast enhancement
5. **Canny Edge Detection** (thresholds 50/150)
6. **Otsu thresholding** — tooth segmentation
7. Find top 3 contours by area → draw red bounding boxes (suspicious regions)
8. Save side-by-side `original | edges | annotated` PNG to `processed/`

The annotated image is what you see in the result card.

---

## 🧠 CNN Architecture

Defined in `backend/models/cnn_model.py`:

```
Input (224×224×3)
→ Conv(32) → BN → MaxPool
→ Conv(64) → BN → MaxPool
→ Conv(128) → BN → MaxPool
→ Conv(128) → BN → MaxPool
→ GlobalAveragePooling
→ Dropout(0.4)
→ Dense(128, relu)
→ Dropout(0.3)
→ Dense(3, softmax)
```

A `--transfer` flag in the training script switches to **MobileNetV2** (frozen ImageNet backbone + custom head), which usually gives much better accuracy on small datasets.

---

## 📸 Screenshots (placeholders)

> Add your own screenshots here once the app is running:
> - `docs/screenshots/login.png`
> - `docs/screenshots/dashboard.png`
> - `docs/screenshots/result.png`
> - `docs/screenshots/history.png`
> - `docs/screenshots/dark-mode.png`

---

## 🩹 Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError: No module named 'flask'` | You forgot to activate the venv. Run the activation command from Step 2. |
| `npm: command not found` | Install Node.js from https://nodejs.org and restart your terminal. |
| `tensorflow` install fails on Windows | Make sure you're on Python 3.10 or 3.11 (TF doesn't yet support 3.12 well). |
| OpenCV install fails on macOS Apple Silicon | Use `pip install opencv-python-headless` instead. |
| CORS error in browser | Make sure the backend is running on port 5000 and you accessed the frontend via http://localhost:3000 (not file://). |
| PostgreSQL connection refused | Either start the PostgreSQL service or comment out `DATABASE_URL` in `.env` to fall back to SQLite. |
| 401 Unauthorized after login | Token expired (24 h). Just sign in again. |

---

## 🧰 Useful Commands Cheat-Sheet

### Backend
```bash
cd backend
source venv/bin/activate          # macOS/Linux
venv\Scripts\activate             # Windows
python app.py                     # start API on :5000
python scripts/init_db.py         # reset/seed DB
python scripts/train_model.py     # train AI model
```

### Frontend
```bash
cd frontend
npm install                       # install deps
npm start                         # start dev server on :3000
npm run build                     # production build
```

---

## ⚠️ Disclaimer

This software is built for **educational and decision-support purposes only**. It is **not** a certified medical device and does **not** replace professional dental diagnosis. Always consult a licensed dentist for clinical decisions.

---

## 📝 License

MIT — feel free to learn from, adapt, and build on this code.
