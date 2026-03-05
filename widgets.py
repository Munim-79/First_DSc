import streamlit as st
import pandas as pd

st.title("Data Science and AI Batch 05")

name = st.text_input("Enter your name: ")

if name:
    st.write(f"Hello, {name}!!! Welcome to our AI Class")

age = st.slider("Select your age: ",0,100,25)

st.write(f"{name}! Do remember,your age is {age}.")

options = ["Python", "Java","C++","Javascript"]

choice = st.selectbox("Choose your favorite language: ",options)

st.write(f"You selected {choice}")

data = {"Name": ["John","Jame","Jack","Sam"],
        "Age": [20,45,67,21],
        "City": ["Newyork", "Los Angeles", "Chicago","Houston"]}

df = pd.DataFrame(data)

df.to_csv("sampledata.csv")

st.write(df)

upload_file = st.file_uploader("Choose a CSV file", type ="csv")

if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.write(df)