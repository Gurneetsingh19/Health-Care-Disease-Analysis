# Health-Care-Disease-Analysis
# 🏥 Healthcare Disease Analysis (1990-2021)

## 📌 Overview
This project is an in-depth data analysis and visualization dashboard focused on global healthcare and disease trends over a 31-year period (1990 to 2021). It allows users to explore health data from multiple angles, offering deep insights into how different diseases have impacted various regions over time. 

The standout feature of this project is a **Dataset-Specific Chatbot**—a focused AI tool built exclusively to query and retrieve insights directly from the dataset, completely bypassing generic or casual conversation. 

This project was proudly developed at **DAVIET** to showcase the intersection of data science, user experience, and specialized AI tools.

## ✨ Key Features
* **🌍 Geographical Analysis:** View health data from different angles, including Continent-wise and Country-wise breakdowns.
* **🦠 Multi-Disease Filtering:** Select and compare multiple diseases simultaneously to find correlations or contrasting trends.
* **📅 Temporal Trends:** Filter and analyze data year-by-year from 1990 to 2021.
* **📊 Raw Data Overview:** A dedicated section for users to inspect the `Health_Care_dataset_f.csv` dataset, ensuring transparency and trust in the visualizations.
* **🤖 Analytical Data Chatbot:** A specialized, strict NLP chatbot. It doesn't do "Hello" or "Hi"—it acts entirely as a data query assistant. Ask it specific questions about the dataset, and it will return exact figures and analytical insights.

## 🖥️ System Architecture & UI
This application is built with a modular, multi-page user interface designed for seamless navigation and secure access. 
* **Secure Authentication:** Built-in user registration and login system backed by local SQLite databases.
* **Multi-Page Dashboard:** Structured navigation allowing users to easily switch between different analytical views, raw data inspection, and the chatbot interface.
* **Custom Styling:** Tailored visual experience utilizing custom branding assets (`logo.png`) and background elements (`image_back.png`).

## 🛠️ Tech Stack
* **Frontend/UI:** Streamlit (Multi-page app structure)
* **Data Analysis:** Python, Pandas, NumPy
* **Data Visualization:** Matplotlib / Seaborn / Plotly
* **Database:** SQLite (for User Authentication)
* **Chatbot / NLP:** [Add your chatbot tech here, e.g., LangChain, OpenAI API]

## 📂 Project Structure
```text
📦 Healthcare-Disease-Analysis
 ┣ 📂 UI/Ui.py                      # Main application entry point
 ┣ 📜 Health_Care_dataset_f.csv  # Main dataset (1990-2021)
 ┣ 📂login_register/registration_health_project.db
    ┣ login_register.py # Registration data
 ┣ 🖼️ image_back.png             # UI Background asset
 ┗ 🖼️ logo.png                   # UI Branding asset
