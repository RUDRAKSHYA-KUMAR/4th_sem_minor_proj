# CareerLens — Student Career Prediction System

An end-to-end ML-powered web application that predicts a student's ideal career domain based on their academic performance, personality traits, and passion features.

---

## 📁 Project Structure

```
project/
│
├── backend/
│   ├── main.py          # FastAPI application & /predict endpoint
│   ├── model.py         # ML model loader & predictor
│   ├── utils.py         # Helper utilities
│   ├── schemas.py       # Pydantic request/response schemas
│   ├── model.pkl        # Trained RandomForestClassifier (auto-generated)
│   └── requirements.txt
│
├── frontend/
│   ├── index.html       # Main UI
│   ├── style.css        # Dark academic styling
│   └── script.js        # Dynamic form logic & API integration
│
├── dataset/
│   ├── career_dataset_v2.csv    # Training dataset (2000 rows)
│   └── generate_dataset.py     # Script used to generate the dataset
│
└── README.md
```

---

## 🎯 Career Domains Predicted

| Code | Domain     |
|------|-----------|
| 0    | Technology |
| 1    | Medical    |
| 2    | Commerce   |
| 3    | Arts       |
| 4    | Defence    |

---

## ⚙️ Setup Instructions

### Prerequisites

- Python 3.9 or higher
- pip

---

### Step 1 — Clone / Extract the project

```bash
cd project/
```

---

### Step 2 — Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

---

### Step 3 — Train the Model (first time only)

The model is pre-trained and saved as `backend/model.pkl`.  
If you need to retrain it from scratch, run:

```bash
cd dataset
python generate_dataset.py        # regenerates the CSV
cd ..
python3 - <<'EOF'
import pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv("dataset/career_dataset_v2.csv")
FEATURES = [
    "stream","math_marks","physics_marks","chemistry_marks","biology_marks",
    "language_marks","accountancy_marks","business_marks","economics_marks",
    "history_marks","political_science_marks","geography_marks",
    "sociology_marks","psychology_marks","personality","stress_tolerance",
    "strength","talent_area","experience","consistency","training_type",
    "performance_level","public_exposure","risk_tolerance","family_support"
]
X, y = df[FEATURES], df["career_domain"]
clf = RandomForestClassifier(n_estimators=300, random_state=42, class_weight="balanced", n_jobs=-1)
clf.fit(X, y)
joblib.dump(clf, "backend/model.pkl")
print("Model saved!")
EOF
```

---

### Step 4 — Run the Backend

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
✅ Model loaded successfully.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

API docs are available at: **http://127.0.0.1:8000/docs**

---

### Step 5 — Open the Frontend

Simply open the HTML file in your browser:

```bash
# macOS
open frontend/index.html

# Linux
xdg-open frontend/index.html

# Windows
start frontend/index.html
```

Or drag-and-drop `frontend/index.html` into any modern browser.

> **Note:** The frontend connects to `http://127.0.0.1:8000` by default.  
> If your backend runs on a different host/port, edit `API_BASE` at the top of `frontend/script.js`.

---

## 🌐 API Reference

### `POST /predict`

**Request body:**

```json
{
  "stream": 0,
  "math_marks": 85,
  "physics_marks": 78,
  "chemistry_marks": 72,
  "biology_marks": 0,
  "language_marks": 80,
  "accountancy_marks": 0,
  "business_marks": 0,
  "economics_marks": 0,
  "history_marks": 0,
  "political_science_marks": 0,
  "geography_marks": 0,
  "sociology_marks": 0,
  "psychology_marks": 0,
  "personality": 0,
  "stress_tolerance": 4,
  "strength": 2,
  "talent_area": 7,
  "experience": 1,
  "consistency": 3,
  "training_type": 0,
  "performance_level": 2,
  "public_exposure": 2,
  "risk_tolerance": 3,
  "family_support": 4
}
```

**Response:**

```json
{
  "predicted_domain": "Technology",
  "domain_code": 0,
  "confidence": 74.3
}
```

---

## 🔢 Encoding Reference

| Feature | Values |
|---------|--------|
| stream | 0=Science, 1=Commerce, 2=Arts |
| personality | 0=Introvert, 1=Extrovert, 2=Ambivert |
| strength | 0=Creative, 1=Leadership, 2=Logical |
| talent_area | 0=Dance, 1=Singing, 2=Instrument Playing, 3=Sports, 4=Drawing, 5=Sculpting, 6=Painting, 7=Other |
| experience | 0=1–2 yrs, 1=3–5 yrs, 2=6+ yrs |
| consistency | 0=Yearly, 1=Monthly, 2=Weekly, 3=Daily |
| training_type | 0=Self Learning, 1=Professional Training |
| performance_level | 0=None, 1=School, 2=District, 3=State, 4=National, 5=International |
| stress_tolerance | 1–5 (slider) |
| public_exposure | 1–5 (slider) |
| risk_tolerance | 1–5 (slider) |
| family_support | 1–5 (slider) |

---

## 🧠 ML Model Details

- **Algorithm:** RandomForestClassifier (scikit-learn)
- **Trees:** 300 estimators
- **Class weighting:** Balanced (handles class imbalance)
- **Features:** 25 input features
- **Persistence:** joblib (.pkl)

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python FastAPI |
| ML | scikit-learn RandomForest |
| Validation | Pydantic v2 |
| Frontend | HTML5 + CSS3 + Vanilla JS |
| Fonts | Playfair Display, DM Mono, DM Sans |
| Model Storage | joblib |

---

## ❓ Troubleshooting

**"Cannot connect to backend"**  
→ Make sure uvicorn is running: `uvicorn main:app --reload --port 8000`

**"Model file not found"**  
→ Run the training script in Step 3 above.

**CORS errors in browser console**  
→ The backend allows all origins by default. Ensure you're hitting `http://127.0.0.1:8000` (not `https`).

**Validation errors (422)**  
→ Check that all dropdown values are selected and marks are in the 0–100 range.
