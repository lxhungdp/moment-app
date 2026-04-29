import streamlit as st

st.title("Moment of Inertia Calculator")

b = st.number_input("Width b (mm)", value=300.0)
h = st.number_input("Height h (mm)", value=600.0)

if st.button("Calculate"):
    Ix = b * h**3 / 12
    Iy = h * b**3 / 12

    st.success("Done")
    st.write(f"Ix = {Ix:,.2f} mm⁴")
    st.write(f"Iy = {Iy:,.2f} mm⁴")