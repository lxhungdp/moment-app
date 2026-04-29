import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Point Plotter", layout="wide")
st.title("Point Plotter")

if "points" not in st.session_state:
    st.session_state.points = []

left, right = st.columns([1, 2])

with left:
    st.subheader("Input Points")

    # Column headers
    h1, h2, _ = st.columns([4, 4, 1])
    h1.markdown("**X**")
    h2.markdown("**Y**")

    # Confirmed points (read-only rows)
    to_delete = None
    for i, (px, py) in enumerate(st.session_state.points):
        c1, c2, c3 = st.columns([4, 4, 1])
        c1.number_input("X", value=float(px), disabled=True,
                        label_visibility="collapsed", key=f"disp_x_{i}")
        c2.number_input("Y", value=float(py), disabled=True,
                        label_visibility="collapsed", key=f"disp_y_{i}")
        if c3.button("✕", key=f"del_{i}"):
            to_delete = i

    if to_delete is not None:
        st.session_state.points.pop(to_delete)
        st.rerun()

    # New point input row
    c1, c2, _ = st.columns([4, 4, 1])
    new_x = c1.number_input("X", value=0.0, key="new_x",
                             label_visibility="collapsed")
    new_y = c2.number_input("Y", value=0.0, key="new_y",
                             label_visibility="collapsed")

    if st.button("Add Point", use_container_width=True, type="primary"):
        st.session_state.points.append((new_x, new_y))
        del st.session_state["new_x"]
        del st.session_state["new_y"]
        st.rerun()

    if st.session_state.points:
        if st.button("Clear All", use_container_width=True):
            st.session_state.points = []
            st.rerun()

with right:
    st.subheader("Canvas")

    confirmed = st.session_state.points
    fig = go.Figure()

    if confirmed:
        xs = [p[0] for p in confirmed]
        ys = [p[1] for p in confirmed]

        # Confirmed polyline with point labels
        fig.add_trace(go.Scatter(
            x=xs, y=ys,
            mode="lines+markers+text",
            line=dict(color="#2563EB", width=2.5),
            marker=dict(size=9, color="#2563EB"),
            text=[f"P{i+1}" for i in range(len(confirmed))],
            textposition="top center",
            name="Confirmed",
        ))

        # Live dashed segment from last confirmed point to current input
        last_x, last_y = confirmed[-1]
        fig.add_trace(go.Scatter(
            x=[last_x, new_x],
            y=[last_y, new_y],
            mode="lines+markers",
            line=dict(color="#F59E0B", width=2, dash="dash"),
            marker=dict(size=9, color="#F59E0B", symbol="circle-open"),
            name=f"P{len(confirmed)+1} (live)",
        ))
    else:
        # Show live position of first point before anything is confirmed
        fig.add_trace(go.Scatter(
            x=[new_x], y=[new_y],
            mode="markers",
            marker=dict(size=10, color="#F59E0B", symbol="circle-open"),
            name="P1 (live)",
        ))

    fig.update_layout(
        height=520,
        plot_bgcolor="#F8FAFC",
        xaxis=dict(title="X", gridcolor="#E2E8F0",
                   zeroline=True, zerolinecolor="#94A3B8"),
        yaxis=dict(title="Y", gridcolor="#E2E8F0",
                   zeroline=True, zerolinecolor="#94A3B8",
                   scaleanchor="x", scaleratio=1),
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01),
        margin=dict(l=40, r=20, t=20, b=40),
    )

    st.plotly_chart(fig, use_container_width=True)
