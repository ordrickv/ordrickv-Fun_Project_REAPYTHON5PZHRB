# 🎯 Career Finder Mini Quiz App

A simple **Streamlit-based mini quiz application** that helps users discover which **digital career** suits them best based on their preferences.

This project was created as part of a bootcamp fun project to practice **Python, Streamlit, UI flow, and basic logic**.

---

## 🚀 Features

* Multi-page quiz using **Streamlit session state**
* Multiple choice questions with **radio buttons**
* Career scoring system:

  * Programmer
  * UI/UX Designer
  * Data Analyst
  * Fullstack Developer
* Back button with **double-click confirmation**
* Personalized result based on user answers
* Interactive UI elements (balloons, emojis, GIFs/images-ready)

---

## 🧠 How It Works

1. User enters their **name and zodiac**
2. User answers 3 quiz questions
3. Each answer increases a score for a specific career path
4. The app determines the highest score
5. The final page displays the most suitable career

All user inputs are stored using `st.session_state`, so data is not lost when navigating between pages.

---

## 🛠️ Tech Stack

* Python
* Streamlit

---

## 📦 Installation

1. Clone this repository

```bash
git clone https://github.com/your-username/career-finder-streamlit.git
```

2. Install dependencies

```bash
pip install streamlit
```

3. Run the app

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
.
├── app.py
├── assets/        # (optional) images / gifs
└── README.md
```

---

## 🎨 Future Improvements

* Add GIFs and images for each career result
* Improve UI layout with columns and icons
* Add more questions and career options
* Deploy the app online (Streamlit Cloud)

---

## 👨‍💻 Author
Ordrick Valencio
