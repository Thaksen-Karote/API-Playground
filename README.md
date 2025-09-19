# Me-API Playground

Me-API Playground is a personal data API built using **Flask (Python)**, **PostgreSQL**, and a simple **HTML/CSS/JavaScript frontend**.  
It serves profile information such as skills, projects, education, and work experience through API endpoints.

---

## 🚀 Features
- RESTful API using Flask  
- PostgreSQL database with related tables: Profile, Skills, Projects, Work  
- CORS enabled for frontend integration  
- Example HTML/JS frontend for fetching and displaying data  

---

## 🗄️ Database Setup
The database schema and sample data are stored in **database.sql**.  

### Steps:
1. Create a new PostgreSQL database:
   CREATE DATABASE me_api;

2. Import schema and data from file:
   psql -U postgres -d me_api -f database.sql

---

## ⚙️ Project Setup

1. Clone the Repository  
   git clone https://github.com/Thaksen-Karote/API-Playground  
   cd me-api-playground  

2. Create Virtual Environment & Install Dependencies  
   python -m venv venv  
   source venv/bin/activate      # Linux/Mac  
   venv\Scripts\activate         # Windows  

   pip install -r requirements.txt  

3. Run Flask App  
   python app.py  

API will be available at:  
http://127.0.0.1:5000  

---

## 📌 Example Endpoints
- GET /profile  
- GET /skills  
- GET /skills/top  
- GET /projects  
- GET /work  
- GET /search?q=python  

---

## 📂 Project Structure
me-api-playground/  
│── app.py  
│── database.sql  
│── requirements.txt  
│── README.md  
│── static/  
│   └── index.html  

---

## 📤 Uploading to GitHub

1. Initialize git and add files:  
   git init  
   git add .  
   git commit -m "Initial commit - Flask API with PostgreSQL"  

2. Create a new repo on GitHub (example: **me-api-playground**).  

3. Link local project to GitHub:  
   git remote add origin https://github.com/Thaksen-Karote/API-Playground  
   git branch -M main  
   git push -u origin main  

4. To upload or update the **database.sql** file:  
   git add database.sql  
   git commit -m "Updated database.sql with schema and sample data"  
   git push origin main  

---

## 💡 Author
**Thaksen Karote**
resume https://drive.google.com/file/d/1Uurbdh1TuxhUGOK7HMPRW_FPifXZTK6G/view?usp=drive_link
