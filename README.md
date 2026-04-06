# 🚀 GitHub Cloud Connector (Django REST API)

## 📌 Overview

This project is a **GitHub Cloud Connector** built using **Django REST Framework (DRF)**.
It integrates with the **GitHub REST API** to perform operations like fetching repositories, managing issues, retrieving commits, and creating pull requests.

This project demonstrates:

* External API integration
* Secure authentication handling
* REST API design
* Clean and modular backend architecture

---

## 🛠️ Tech Stack

* **Backend:** Python
* **Framework:** Django, Django REST Framework
* **API Docs:** Swagger (drf-yasg)
* **HTTP Client:** Requests
* **Environment Management:** python-dotenv

---

## 🔐 Authentication

This project uses **GitHub Personal Access Token (PAT)**.

### Steps:

1. Go to GitHub → Settings → Developer Settings → Personal Access Tokens
2. Generate a new token with required permissions (`repo`, `user`)
3. Create a `.env` file in the root directory:

```
GITHUB_TOKEN=your_personal_access_token
```

⚠️ Do NOT hardcode tokens in the source code.

---

## 📂 Project Structure

```
github_connector/
│
├── api/
│   ├── views.py
│   ├── github_service.py
│   ├── urls.py
│
├── github_connector/
│   ├── settings.py
│   ├── urls.py
│
├── .env
├── manage.py
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/github-connector.git
cd github-connector
```

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```
pip install django djangorestframework drf-yasg python-dotenv requests
```

### 4️⃣ Run Migrations

```
python manage.py migrate
```

### 5️⃣ Start Server

```
python manage.py runserver
```

---

## 🌐 API Endpoints

### 🔹 1. Get Repositories

```
GET /api/repos/?username={username}
```

---

### 🔹 2. List Issues

```
GET /api/issues/?owner={owner}&repo={repo}
```

---

### 🔹 3. Create Issue

```
POST /api/create-issue/
```

#### Body:

```json
{
  "owner": "your-username",
  "repo": "repo-name",
  "title": "Test Issue",
  "body": "Created using API"
}
```

---

### 🔹 4. Get Commits

```
GET /api/commits/?owner={owner}&repo={repo}
```

---

### ⭐ 5. Create Pull Request (Bonus)

```
POST /api/create-pr/
```

#### Body:

```json
{
  "owner": "your-username",
  "repo": "repo-name",
  "title": "New PR",
  "head": "feature-branch",
  "base": "main",
  "body": "PR description"
}
```

---

## 📘 API Documentation (Swagger)

Interactive API documentation available at:

```
http://127.0.0.1:8000/swagger/
```

Alternative:

```
http://127.0.0.1:8000/redoc/
```

---

## ⚠️ Error Handling

* Handles invalid inputs
* Handles GitHub API errors
* Returns meaningful JSON responses

---

## ✅ Features Implemented

✔ GitHub API integration
✔ Secure authentication using environment variables
✔ REST API endpoints
✔ Swagger API documentation
✔ Modular service-based architecture

---

## ⭐ Bonus Features

✔ Create Pull Requests
✔ Interactive Swagger UI

---



## 👨‍💻 Author

**Mahadev Yelure**

---

## 📜 License

This project is for educational and assignment purposes.
