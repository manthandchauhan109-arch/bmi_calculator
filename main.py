import streamlit as st

st.title("BMI Calculator")

height = st.slider("Enter your height in cm", 100, 250, 175)
weight = st.slider("Enter your weight in kg", 40, 200, 70)

bmi = weight / ((height / 100) ** 2)
st.write(f"Your BMI is: {bmi:.2f}")

if bmi < 18.5:
    st.info("Category: Underweight")
elif bmi < 25:
    st.success("Category: Normal weight")
elif bmi < 30:
    st.warning("Category: Overweight")
else:
    st.error("Category: Obesity")

st.write("### BMI Categories")
st.write("Underweight: < 18.5")
st.write("Normal weight: 18.5 - 24.9")
st.write("Overweight: 25 - 29.9")
st.write("Obesity: >= 30")
