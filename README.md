# 🚀 Insurance Premium Prediction API

A FastAPI-based machine learning API that predicts **insurance premium category (Low / Medium / High)**.

---

## 📌 Important Setup (Before Running API)

⚠️ The trained model file (`model.pkl`) is **not included in this repository**.

You must generate it by running the Jupyter Notebook.

---

## 🧠 Step 1: Generate Model

Navigate to:

app/models/content/fastapi-ml-model.ipynb


### Run the notebook:

```bash
  jupyter notebook
```

Open fastapi-ml-model.ipynb

Run all cells

This will generate:

app/models/model.pkl

## ⚙️ Step 2: Setup Project

**Create virtual environment**

```bash
  python -m venv .venv
```
**Activate:**

```bash
  # Windows
  .venv\Scripts\activate

  # Mac/Linux
  source .venv/bin/activate
```

**Install dependencies**

```bash
  pip install -r requirements.txt
```

## ▶️ Step 3: Run FastAPI Server

```bash
  uvicorn app.main:app --reload
```
---
## 📄 API Documentation (Swagger UI)

Once the server is running, you can access interactive API docs at:

```bash
    http://127.0.0.1:8000/docs
```

👉 This provides:

- Try out APIs directly from browser  
- View request/response schemas  
- Test your `/predict` endpoint easily



