import streamlit as st 
import pandas as pd
import numpy as np

# Load the Kaggle movies dataset which contains the data of movies on Netflix
data = pd.read_csv("movies.csv")
# This will render the CSV data as an interactive table
st.write(data)


st.write("## My Cool Chart") 

# Generate the dataset
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["a", "b", "c"]
)

# Plot the data
st.bar_chart(chart_data)
st.line_chart(chart_data)