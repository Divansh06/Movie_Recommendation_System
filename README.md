# 🎬 CineMatch — AI Movie Recommendation System

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange?style=flat&logo=scikit-learn)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?style=flat&logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green?style=flat&logo=pandas)
![TMDB](https://img.shields.io/badge/TMDB-API-yellow?style=flat)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat)

## 📌 About The Project
CineMatch is an end-to-end AI-powered Movie Recommendation System built in 2 versions — from a basic ML model to a full-stack web application with real movie posters and a modern UI.

The system analyzes movie genres, cast, director, keywords, and overview to recommend the top 5 most similar movies — just like Netflix!

---

## 🔖 Version 1 — Basic ML Model

### 🎯 How It Works
User gives Movie Name
↓
TF-IDF Vectorization on tags
↓
Cosine Similarity calculated
↓
Top 5 Similar Movies returned!


### 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data loading and cleaning |
| Scikit-learn | TF-IDF + Cosine Similarity |
| Jupyter Notebook | Development environment |

### 📈 Result Example
Input  → "The Dark Knight"
Output → Batman Begins
The Dark Knight Rises
Inception
Interstellar
The Prestige

---

## 🔖 Version 2 — CineMatch Web App

### 🎯 How It Works

User selects Movie on Web App
↓
CountVectorizer + Cosine Similarity
↓
Top 5 Movies fetched
↓
Real Posters loaded via TMDB API
↓
Displayed on Modern Streamlit UI!

### ✨ Features
- 🎬 Content-based movie recommendations
- 🖼️ Real movie posters via TMDB API
- 🌐 Modern responsive web app
- 🧠 NLP — genres + cast + director + keywords
- 🎨 Custom gradient UI design
- 📦 Pickle-based model saving
- 🌿 Stemming via NLTK

### 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| Python | Core programming language |
| Pandas + NumPy | Data processing |
| NLTK | Stemming & NLP |
| Scikit-learn | CountVectorizer + Cosine Similarity |
| Streamlit | Web application |
| TMDB API | Real movie posters |
| Pickle | Model saving & loading |

### 📂 Project Structure

Movie-Recommendation-System/
├── 📓 Movie_recomm(Version_1).ipynb
├── 📓 Movie_recomm(Version_2).ipynb
├── 🐍 app.py
├── 🎬 movies.pkl
├── 📄 README.md
├── 📄 .gitignore

### 🚀 How To Run
```bash
# Step 1 - Clone karo
git clone https://github.com/Divansh06/Movie-Recommendation-System.git

# Step 2 - Libraries install karo
pip install pandas scikit-learn numpy streamlit requests nltk python-dotenv

# Step 3 - .env file banao
TMDB_API_KEY=teri_api_key

# Step 4 - Run karo
streamlit run app.py
```

---

## 📊 Dataset
- **Source:** TMDB 5000 Movie Dataset — Kaggle
- **Size:** 5000 movies
- **Features Used:** Title, Genres, Overview, Keywords, Cast, Director

---

## 🖼️ Screenshots

### Version 2 — Web App
> ### 🚀 How To Run
```bash
# Step 1 - Clone karo
git clone https://github.com/Divansh06/Movie-Recommendation-System.git

# Step 2 - Libraries install karo
pip install pandas scikit-learn numpy streamlit requests nltk python-dotenv

# Step 3 - .env file banao
TMDB_API_KEY=teri_api_key

# Step 4 - Run karo
streamlit run app.py
```

---

## 📊 Dataset
- **Source:** TMDB 5000 Movie Dataset — Kaggle
- **Size:** 5000 movies
- **Features Used:** Title, Genres, Overview, Keywords, Cast, Director

---

## 🖼️ Screenshots

### Version 2 — Web App
> <img width="1919" height="936" alt="Screenshot 2026-05-22 104047" src="https://github.com/user-attachments/assets/13dee292-2471-445d-b1d0-d7a136b44626" />


---

## 👨‍💻 Author
**Divanshu Sharma**
B.Tech CSE (AI & ML) — JIET Jodhpur
📧 divansh277@gmail.com
🔗 GitHub: github.com/Divansh06
🔗 LinkedIn: https://www.linkedin.com/in/divanshu-sharma-4b96751bb/

---

## ⭐ Agar pasand aaya toh Star karo!

---

## 👨‍💻 Author
**Divanshu Sharma**
B.Tech CSE (AI & ML) — JIET Jodhpur
📧 divansh277@gmail.com
🔗 GitHub: github.com/Divansh06
🔗 LinkedIn: https://www.linkedin.com/in/divanshu-sharma-4b96751bb/

---

## ⭐ Agar pasand aaya toh Star karo!
