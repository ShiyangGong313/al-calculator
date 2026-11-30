import math
import streamlit as st

st.title("A-Level Calculator")
st.caption("A small calculator for A-Level Maths and Physics practice")

st.header("Basic operations")
col1, col2 = st.columns(2)
a = col1.number_input("First number", value=0.0)
b = col2.number_input("Second number", value=0.0)
op = st.selectbox("Operation", ["+", "-", "×", "÷"])

if st.button("Calculate"):
    if op == "+":
        st.success(f"Result: {a + b}")
    elif op == "-":
        st.success(f"Result: {a - b}")
    elif op == "×":
        st.success(f"Result: {a * b}")
    else:
        if b == 0:
            st.error("Cannot divide by 0")
        else:
            st.success(f"Result: {a / b}")

st.divider()

st.header("Quadratic equation: ax² + bx + c = 0")
c1, c2, c3 = st.columns(3)
qa = c1.number_input("a", value=1.0)
qb = c2.number_input("b", value=0.0)
qc = c3.number_input("c", value=0.0)

if st.button("Solve"):
    if qa == 0:
        st.error("a cannot be 0 — not a quadratic equation")
    else:
        delta = qb * qb - 4 * qa * qc
        st.write(f"Δ = {delta}")
        if delta > 0:
            x1 = (-qb + math.sqrt(delta)) / (2 * qa)
            x2 = (-qb - math.sqrt(delta)) / (2 * qa)
            st.success(f"Two real roots: x1 = {x1:.4f}, x2 = {x2:.4f}")
        elif delta == 0:
            x = -qb / (2 * qa)
            st.success(f"One repeated root: x = {x:.4f}")
        else:
            st.warning("No real roots")
