import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# UI
st.title("💪 AI Health Habit Coach ")
st.subheader("Enter Your Details")

age = st.number_input("Age", 10, 80)
sleep = st.slider("Sleep Hours", 0, 12)
work = st.slider("Work Hours", 0, 16)
exercise = st.slider("Exercise Hours", 0, 5)
goal = st.text_input("Goal (weight loss, fitness, muscle gain)")

# Button
if st.button("Generate Health Advice"):

    prompt = f"""
    You are an expert health coach.

    Give simple, practical health advice based on:

    Age: {age}
    Sleep: {sleep} hours
    Work: {work} hours
    Exercise: {exercise} hours
    Goal: {goal}

    Keep it:
    - Short
    - Easy to follow
    - Practical tips
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        advice = response.choices[0].message.content

        st.success("✅ Your Health Advice")
        st.write(advice)

    except Exception as e:
        st.error(f"Error: {e}")