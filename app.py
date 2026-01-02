import streamlit as st
import pickle as pkl
import numpy as np
from sklearn.preprocessing import StandardScaler
scaler=StandardScaler()
scaler = pkl.load(open("scaler.pkl", "rb"))
model=pkl.load(open("model.pkl","rb"))

#application building

st.title("CO2 PREDICTION OF CARS")
volume=st.number_input("volume")
weight=st.number_input("weight")
scaled_input = scaler.transform([[volume, weight]])

if(st.button("predict")):
    Prediction=model.predict(scaled_input)
    st.write("predicted CO2",Prediction[0])



