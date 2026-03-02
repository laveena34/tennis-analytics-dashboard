# 🎾 Tennis Analytics Dashboard

An end-to-end sports analytics project built using the SportRadar Tennis API.  
This project demonstrates API integration, ETL pipeline development, relational database design, analytical SQL querying, and interactive dashboard visualization.

---

## 🚀 Project Overview

This project extracts tennis data from the SportRadar API, transforms nested JSON structures into a normalized relational schema, loads the data into MySQL, and provides interactive analytics through a Streamlit dashboard.

It demonstrates:

- API integration
- Data extraction, transformation, and loading (ETL)
- Relational database schema design
- Foreign key & hierarchical relationship handling
- Analytical SQL queries
- Interactive visualizations using Streamlit and Plotly

---

## 🏗 Architecture

SportRadar API  
⬇  
Python ETL Scripts  
⬇  
MySQL Relational Database  
⬇  
SQL Analytics Queries  
⬇  
Streamlit Dashboard (Interactive Visualization)

---

## 🛠 Tech Stack

- Python  
- MySQL  
- Streamlit  
- Plotly  
- SportRadar REST API  
- Pandas  
- mysql-connector-python  

---

## 🗄 Database Schema

### Categories
- category_id (Primary Key)
- category_name

### Competitions
- competition_id (Primary Key)
- competition_name
- type
- gender
- parent_id (Self-referencing Foreign Key)
- category_id (Foreign Key)

### Complexes
- complex_id (Primary Key)
- complex_name

### Venues
- venue_id (Primary Key)
- venue_name
- city_name
- country_name
- country_code
- timezone
- complex_id (Foreign Key)

### Competitors
- competitor_id (Primary Key)
- name
- country
- country_code
- abbreviation

### Competitor_Rankings
- rank_id (Primary Key)
- rank_position
- movement
- points
- competitions_played
- year
- week
- ranking_name
- gender
- competitor_id (Foreign Key)

---

## 📊 Features

### Competitions Dashboard
- Filter competitions by category
- Filter by competition type
- View hierarchical parent-child competitions

### Infrastructure Dashboard
- Filter venues by country
- Top complexes by number of venues
- Interactive bar charts

### Rankings Dashboard
- ATP/WTA leaderboard
- Filter by country
- Adjustable Top N players
- Stable ranking detection (movement = 0)

### Advanced Analytics
- Highest points in current week
- Country-wise competitor distribution
- Total ranking points by country
- Interactive Plotly visualizations

---

## ⚙️ How to Run Locally

### 1️⃣ Clone the Repository

git clone https://github.com/laveena34/tennis-analytics-dashboard.git  
cd tennis-analytics-dashboard  

---

### 2️⃣ Create Virtual Environment

python -m venv venv  
venv\Scripts\activate  

---

### 3️⃣ Install Dependencies

pip install -r requirements.txt  

---

### 4️⃣ Create .env File

Create a file named `.env` in the root directory with:

API_KEY=your_sportsradar_api_key  
DB_PASSWORD=your_mysql_password  

---

### 5️⃣ Run ETL Scripts

python etl_competitions.py  
python etl_complexes.py  
python etl_rankings.py  

---

### 6️⃣ Launch Dashboard

streamlit run app.py  

---

## 🔮 Future Improvements

- Historical time-series ranking tracking
- Scheduled ETL automation
- Docker containerization
- Cloud deployment
- Multi-sport schema generalization
- Performance optimization with indexing
- Authentication layer for users

---

## 📌 Key Learning Outcomes

- Handling nested API data structures
- Designing normalized relational schemas
- Managing foreign key constraints and self-referencing tables
- Writing advanced SQL queries (joins, aggregations, subqueries)
- Building interactive analytical dashboards
- Implementing an end-to-end data pipeline

---

## 👩‍💻 Author

Laveena Mirani  
Tennis Analytics Dashboard Project
