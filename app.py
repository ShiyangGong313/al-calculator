import math
import streamlit as st
from calculator import solve_suvat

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

st.divider()

st.header("SUVAT solver (constant acceleration)")
st.caption("Fill in exactly three values and leave the other two blank")

d1, d2, d3, d4, d5 = st.columns(5)
u_in = d1.text_input("u (m/s)")
v_in = d2.text_input("v (m/s)")
a_in = d3.text_input("a (m/s²)")
s_in = d4.text_input("s (m)")
t_in = d5.text_input("t (s)")

if st.button("Solve SUVAT"):
    try:
        u_val = float(u_in) if u_in.strip() else None
        v_val = float(v_in) if v_in.strip() else None
        a_val = float(a_in) if a_in.strip() else None
        s_val = float(s_in) if s_in.strip() else None
        t_val = float(t_in) if t_in.strip() else None
    except ValueError:
        st.error("Please enter valid numbers only")
    else:
        result, note = solve_suvat(u_val, v_val, a_val, s_val, t_val)
        if result is None:
            st.error(note)
        else:
            units = {"u": "m/s", "v": "m/s", "a": "m/s²", "s": "m", "t": "s"}
            for k in ["u", "v", "a", "s", "t"]:
                st.write(f"**{k}** = {result[k]:.4g} {units[k]}")
            if note:
                st.warning(note)
