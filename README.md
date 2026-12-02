# ✨ Quote Generator with History

A simple and interactive Quote Generator web application built using **Python Flask, SQLite, and an external REST API**. The application fetches random inspirational quotes and saves every generated quote in a database, allowing users to view their previous quotes anytime.

## 🚀 Features

- Generate random inspirational quotes using an external API.
- Display quotes along with their authors.
- Automatically save generated quotes in SQLite database.
- View previously generated quotes in Quote History.
- Display date and time for saved quotes.
- Clear quote history whenever needed.
- Responsive and user-friendly interface.
- Persistent database storage.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database management |
| Requests | External API integration |
| HTML | Frontend structure |
| CSS | UI styling |
| DummyJSON API | Random quote generation |

## 📂 Project Structure

```text
Quote_Generator/
│
├── app.py
├── quotes.db
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

*Note: `quotes.db` is automatically created when the application runs.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Quote_Generator
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

## 🌐 API Integration

This project uses the DummyJSON Quotes API to fetch random inspirational quotes.

**API Endpoint:**

https://dummyjson.com/quotes/random

The application sends an HTTP request to the API, retrieves the quote and author, and stores the response in the SQLite database.

## 🗄️ Database Management

SQLite is used to maintain quote history.

Each saved record contains:

- ID – Unique quote identifier.
- Quote – Generated inspirational quote.
- Author – Name of the quote's author.
- Created At – Date and time of generation.

## 🎯 Project Objective

To understand external API integration, HTTP requests, backend development, JSON data handling, and database operations through a practical web application.

## 👨‍💻 Author

**V. Nithish**

Computer Science and Engineering Student

---

⭐ If you find this project useful, consider giving it a star!
