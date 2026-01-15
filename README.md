# 🏏 Victory Vision – IPL Win Prediction

A **real-time, data-driven IPL match prediction system** built using **Streamlit** and **Machine Learning** that provides:

* 📊 **Live win probability** during the 2nd innings
* 🎯 **Projected final score (target)** for the 1st innings

The application leverages **Logistic Regression** trained on historical IPL match data to deliver intuitive, match-aware predictions that update dynamically based on match situations.

---------------------------------------------------------------

## 🚀 Project Overview

**Victory Vision – IPL Win Prediction** is designed to simulate real-time IPL match scenarios and predict outcomes based on match conditions such as:

* Runs scored
* Wickets fallen
* Overs completed / remaining
* Target score (for 2nd innings)

The project supports **both innings**:

* **1st Innings:** Predicts the *final target score*
* **2nd Innings:** Predicts the *win probability* for both teams

This makes it a complete match intelligence tool rather than a static prediction model.

---------------------------------------------------------------

## 🧠 Machine Learning Approach

### 🔹 Model Used

* **Logistic Regression**

### 🔹 Why Logistic Regression?

* Produces probabilistic outputs (ideal for win probability)
* Interpretable and fast
* Works well with structured match data

---------------------------------------------------------------

## 📌 Prediction Logic

### 🟢 First Innings – Target Score Estimation

The model estimates the **final target score** based on:

* Runs scored till a certain over
* Wickets lost till that point
* Overs remaining
* Runs scored in the **last 5 overs**
* Wickets lost in the **last 5 overs**

This helps simulate momentum and death-over performance.

---------------------------------------------------------

### 🔵 Second Innings – Win Probability Prediction

The win probability model analyzes:

* Target score
* Current score
* Overs remaining
* Wickets remaining

It outputs **real-time win percentages** for both batting and bowling teams.

---------------------------------------------------------------

## 🖥️ Application Screens & Flow

### 🟣 Screenshot 1 – Home Screen (Initial match configuration)

**User Inputs:**

* Batting Team
* Bowling Team
* City (Venue)
* Toss Winner
* Toss Decision (Bat / Bowl)

📌 This screen sets the context for the match and initializes the prediction pipeline.

<img width="1920" height="976" alt="SS1" src="https://github.com/user-attachments/assets/af793e36-2cd1-4b2a-87a4-e3b5e56acf60" />
-----------------------------------------------------------------------------------------------------------------------------------

### 🟠 Screenshot 2 – First Innings Target Prediction

**Additional Inputs Required:**

* Current runs scored
* Overs completed
* Wickets lost
* Runs scored in last 5 overs
* Wickets lost in last 5 overs

📈 **Output:**

<img width="1920" height="970" alt="SS2" src="https://github.com/user-attachments/assets/67bb5fb6-5109-4402-a929-4d61a4a5aee6" />

* Predicted final score (target)

This helps estimate a competitive total based on match momentum.

---------------------------------------------------------------------------------------------------------------------------------

### 🔴 Screenshot 3 – Second Innings (Win Probability – Initial State)

**Inputs:**

* Target score
* Current score
* Overs completed
* Wickets fallen

📊 The system begins computing win probability using historical patterns.

<img width="1920" height="963" alt="SS3" src="https://github.com/user-attachments/assets/79a09536-a7ab-45b2-ad8c-1dc0317b272b" />
---------------------------------------------------------------------------------------------------------------------------------

### 🟢 Screenshot 4 – Second Innings (Live Win Probability)

**Displayed Results:**

* Win probability of Batting Team
* Win probability of Bowling Team

📉 Probabilities dynamically change as inputs are updated, simulating a live match scenario.

<img width="1920" height="962" alt="SS4" src="https://github.com/user-attachments/assets/7049c9f2-409d-4dda-8c87-1631424fe298" />
---------------------------------------------------------------------------------------------------------------------------------

## 🛠️ Tech Stack

* **Frontend & App Framework:** Streamlit
* **Backend / ML:** Python, Scikit-learn
* **Model:** Logistic Regression
* **Data Processing:** Pandas, NumPy
* **Visualization:** Streamlit Components

----------------------------------------------------------------------------------

## 👤 Author

**Manas Divekar**
🎓 B.E. Information Technology
💻 Web Development & Machine Learning Enthusiast

-------------------------------------------------------------------------------

## ⭐ Conclusion

**Victory Vision – IPL Win Prediction** is a complete end-to-end machine learning project that combines sports analytics, probability modeling, and interactive UI to deliver realistic and insightful match predictions. It demonstrates both technical proficiency and practical application of data science in sports.

----------------------------------------------------------------------------------

