import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Basic Streamlit App", page_icon="📊")

st.title("📊 Basic Streamlit App")
st.write("A simple starter app with inputs, a chart, and a data table.")

name = st.text_input("What's your name?", "World")
st.write(f"Hello, **{name}**!")

st.sidebar.header("Chart settings")
points = st.sidebar.slider("Number of points", 10, 500, 100)
series = st.sidebar.multiselect("Series", ["A", "B", "C"], default=["A", "B"])

if series:
    data = pd.DataFrame(np.random.randn(points, len(series)).cumsum(axis=0), columns=series)
    st.subheader("Random walk")
    st.line_chart(data)
    with st.expander("Show raw data"):
        st.dataframe(data)
else:
    st.info("Pick at least one series in the sidebar.")

if st.button("Celebrate"):
    st.balloons()
