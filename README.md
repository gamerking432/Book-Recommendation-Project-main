# 📚 Book Recommendation API

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-Book%20Recommendation-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI Badge" />
</p>

<p align="center">
  <strong>An open-source FastAPI app for recommending books by similarity.</strong><br />
  Lightweight, elegant, and easy to deploy on almost any Python server.
</p>

<p align="center">
  <em>FastAPI • Pandas • scikit-learn • Uvicorn</em>
</p>

---

## ✨ Table of Contents

- [Overview](#-overview)
- [Highlights](#-highlights)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Run Locally](#-run-locally)
- [How to Use](#-how-to-use)
- [Deployment](#-deployment)
- [How It Works](#-how-it-works)
- [Notes](#-notes)
- [Open Source](#-open-source)
- [Quick Start](#-quick-start)

---

## ✨ Overview

This project takes a book title and returns similar recommendations from a prebuilt dataset.

It is designed to be:

- **Open source**
- **Simple to run**
- **Easy to deploy**
- **Easy to extend**

---

## 🌟 Highlights

- FastAPI REST API
- Book recommendation by title
- Clean project structure
- Precomputed similarity artifacts for faster responses
- Deployable on almost any server with Python support
- Friendly JSON responses

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| Backend | FastAPI, Uvicorn |
| Data | Pandas, NumPy |
| Recommendation Logic | scikit-learn |
| Artifact Loading | Joblib |
| Language | Python |

---

## 📁 Project Structure

```bash
.
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── books_data.csv
│   └── final_output.csv
├── artifacts/
│   ├── vector.pkl
│   └── vectorizer.pkl
└── src/
    ├── __init__.py
    └── model.py
```

---

## ⚙️ Installation

### 1) Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2) Create a virtual environment

```bash
python -m venv .venv
```

### 3) Activate it

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 4) Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Locally

Start the API with:

```bash
uvicorn app:app --reload
```

Then open:

- API: `http://127.0.0.1:8000`
- Docs: `http://127.0.0.1:8000/docs`

---

## 📌 How to Use

### 1) Health check

**GET** `/`

Example response:

```json
{
  "message": "API is online! Go to /docs to test it, or use /recommend/{book_name}"
}
```

### 2) Get recommendations

**POST** `/predict/`

#### Request body

```json
{
  "book": "The 48 Laws of Power"
}
```

#### Example `curl`

```bash
curl -X POST "http://127.0.0.1:8000/predict/" ^
  -H "Content-Type: application/json" ^
  -d "{\"book\":\"The 48 Laws of Power\"}"
```

#### Example response

```json
{
  "searched_book": "The 48 Laws of Power",
  "recommendations": [
    {
      "title": "Example Book 1",
      "rating": 4.8
    },
    {
      "title": "Example Book 2",
      "rating": 4.7
    }
  ]
}
```

---

## 🌍 Deployment

This project can be deployed on **any server that supports Python**.

### Basic deployment steps

1. Upload the project files to your server
2. Create a virtual environment
3. Install dependencies
4. Run the app with Uvicorn

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Production tips

For production, place the app behind:

- Nginx
- Apache
- Docker
- A VPS
- A cloud hosting service

You can also use a process manager such as:

- `systemd`
- `supervisor`

---

## 🧠 How It Works

1. The API receives a book title.
2. The recommendation engine loads the dataset and vector artifacts.
3. It finds matching books using similarity scoring.
4. The top recommendations are returned as JSON.

---

## 🧪 Notes

- Keep the `data/` and `artifacts/` folders in place.
- The API expects a JSON body with the `book` field.
- If the title is not found, the API returns a helpful message.

---

## 🤝 Open Source

This project is open source and can be freely used, modified, and deployed on any server.

Feel free to fork it, improve it, and build on top of it.

---

## ✅ Quick Start

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Then visit:

```bash
http://127.0.0.1:8000/docs
