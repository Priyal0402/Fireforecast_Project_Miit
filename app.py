import streamlit as st
import pandas as pd
import numpy as np
import pickle

# load the model
model = pickle.load(open('model_Fireforecast_dtc.pkl', 'rb'))

l=['day','month','year','Temperature','RH','Ws','Rain','FFMC','DMC','DC','ISI','BUI','FWI','Region']

st.title('FireForecast Web app')
st.write('This App predicts the fireforcast')
# User will add the input parameters
day = st.slider('Day', 1, 31, 15)
month = st.slider('Month', 6, 9, 7)  
year = st.selectbox('Year',[2012])  
Temperature = st.slider('Temperature (°C)', 22.0, 42.0, 32.0)
RH = st.slider('Relative Humidity (%)', 21, 90, 63)
Ws = st.slider('Wind Speed (km/h)', 6, 29, 15)
Rain = st.slider('Rainfall (mm)', 0.0, 16.8, 0.0)
FFMC = st.slider('FFMC Index', 28.6, 96.0, 83.3)
DMC = st.slider('DMC Index', 0.7, 65.9, 11.3)
DC = st.slider('DC Index', 6.9, 220.4, 33.1)
ISI = st.slider('ISI Index', 0.0, 19.0, 3.5)
BUI = st.slider('BUI Index', 1.1, 68.0, 12.4)
FWI = st.slider('FWI Index', 0.0, 31.1, 4.2)
Region = st.slider('Region', 0, 1, 0)

# convert user input into dict
user_data = inputs = {
    'day': day,
    'month': month,
    'year': year,
    'Temperature': Temperature,
    'RH': RH,
    'Ws': Ws,
    'Rain': Rain,
    'FFMC': FFMC,
    'DMC': DMC,
    'DC': DC,
    'ISI': ISI,
    'BUI': BUI,
    'FWI': FWI,
    'Region': Region
}

# convert user_dict into dataframe
user_df=pd.DataFrame([user_data])
# Show the df to user
st.subheader('User Input parameters')
st.write(user_df)

# Apply the model to make predictions
if st.button('Predict'):
    result = model.predict(user_df)
    final_result=result[0]

    if final_result == 0:
        st.success('🔥 No Fire')
    else:
        st.error('⚠️ Fire Detected')
