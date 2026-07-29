📌 Project Overview


The **AI Health Habit Coach** is a Streamlit-based web application powered by the Groq API. It generates personalized health and lifestyle recommendations based on user inputs such as age, sleep schedule, work hours, exercise time, and fitness goals.

The goal of this project is to help users build better daily habits by providing structured routines, fitness guidance, diet suggestions, and wellness tips using AI.


❗ Problem Statement


Many individuals struggle to maintain a healthy lifestyle due to:

- Lack of personalized guidance
- Poor time management between work and health
- Inconsistent sleep and exercise routines
- Limited access to affordable health coaching

Existing solutions are either too generic, expensive, or not easily accessible.

.
💡 Proposed Solution


This project provides an **AI-powered Health Habit Coach** that:

- Accepts user-specific inputs (age, sleep, work, exercise, goals)
- Uses a powerful LLM via Groq API to generate personalized plans
- Delivers structured health advice including:
  - Daily routines
  - Exercise plans
  - Diet suggestions
  - Sleep improvement tips

The solution is lightweight, fast, and accessible through a simple web interface built with Streamlit.

🏗️ Project Structure



health-coach-ai/
│
├── app.py # Main Streamlit application
├── .env # API key configuration
├── requirements.txt # Dependencies
└── README.md # Project documentation


---


## ▶️ How to Use the Agent

1. Launch the application:

streamlit run app.py


2. Enter your details:
- Age
- Sleep hours
- Work hours
- Exercise duration
- Health goal (e.g., weight loss, fitness)

3. Click on **"Generate Health Plan"**

4. The AI agent will generate:
- Morning routine
- Exercise plan
- Diet suggestions
- Work-life balance tips
- Sleep improvement advice

5. Review and follow the personalized recommendations.

## 📄 Output

Once the user enters their details and clicks **"Generate Health Plan"**, the application sends the input data to the Groq API and displays the AI-generated health recommendations directly on the screen.

### 🔄 How Output is Generated

1. User provides inputs:
   - Age
   - Sleep hours
   - Work hours
   - Exercise duration
   - Health goal

2. The app creates a structured prompt and sends it to the Groq model.

3. The Groq API processes the request using a Large Language Model.

4. The response is returned and displayed in the Streamlit interface.


