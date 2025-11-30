# 🔗 CodeAlpha - Simple URL Shortener

A simple and efficient **URL Shortener** built using **Flask** and **SQLite** as part of my **CodeAlpha Backend Development Internship**.

This project allows users to convert long URLs into short, shareable links with instant redirection support. It also includes a REST API endpoint for developers to integrate into their applications.

---

## 🚀 Features

- 🌐 Shorten any long URL into a 9unique short code  
- 💾 Stores data using SQLite database  
- 🔁 Redirects users to the original long URL  
- 🧠  API endpoint for programmatic access  
- 🖥️ Simple and clean HTML frontend interface  

---

## 🏗️ Tech Stack

- **Backend:** Flask (Python)  
- **Database:** SQLite  
- **Frontend:** HTML, CSS  
- **Tools:** Postman / cURL for API testing  

---

## ⚙️ Installation & Setup

1. **Clone this repository**
   ```bash
   git clone https://github.com/Gouthamvallala/CodeAlpha_simple_url_shortener.git
   cd CodeAlpha_simple_url_shortener
   ```

2. **Install dependencies**
   ```bash
   pip install flask
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access in browser**
   ```
   http://127.0.0.1:5000
   ```

---

## 🧠 API Usage

**Endpoint:**  
`POST /api/shorten`

**Request Body (JSON):**
```json
{
  "long_url": "https://www.example.com"
}
```

**Response:**
```json
{
  "short_url": "http://127.0.0.1:5000/aB12Xy"
}
```

**Redirect:**  
Visiting the shortened URL (e.g., `/aB12Xy`) will redirect you to the original long URL.

---

## 📁 Project Structure

```
url_shortener/
│
├── app.py               # Flask backend
├── urls.db              # SQLite database (auto-created)
└── templates/
    └── index.html       # Basic frontend page
```

---

## 🎯 Learning Outcomes

- Implemented RESTful API endpoints using Flask  
- Worked with SQLite database for data persistence  
- Handled URL redirection and short code generation  
- Gained hands-on backend development experience  

---

## 🧑‍💻 Author

**Vallala Goutham** 
🌐 [GitHub Profile](https://github.com/Gouthamvallala)

---
