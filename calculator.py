import streamlit as st

# Set up the app title and layout
st.set_page_config(page_title="Calculator", page_icon="🧮")
st.title("🧮 Basic Calculator")

# Input fields
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Operation selection
operation = st.radio("Select operation", ["Addition", "Subtraction", "Multiplication", "Division"])

# Perform calculation
if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
    elif operation == "Subtraction":
        result = num1 - num2
    elif operation == "Multiplication":
        result = num1 * num2
    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"
    st.success(f"Result: {result}")
