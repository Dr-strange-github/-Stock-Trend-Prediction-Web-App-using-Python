import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pandas_datareader as data
import yfinance as yf
from keras.models import load_model
import streamlit as st


start = '2005-01-01'
end = '2025-07-01'


st.title('Stock Trend Predection')

user_input = st.text_input('Enter Stock Ticker', 'AAPL')
df = yf.download (user_input , start=start, end=end)


# here i am describing data

st.subheader('Data from 2005-01-01 - 2025-07-01')
st.write(df.describe())

#visulization

#fisrt graph
st.subheader('closing price vs time graph')
fig= plt.figure(figsize=(12,6))
plt.plot(df.Close)
st.pyplot(fig)

#100 days Moving Avg graph
st.subheader('closing price vs time graph with 100 days moving avg')
ma100 =df.Close.rolling(100).mean()
fig= plt.figure(figsize=(12,6))
plt.plot(ma100)
plt.plot(df.Close)
st.pyplot(fig)

#200 days Moving Avg graph
st.subheader('closing price vs time graph with 100 days moving avg across 200 days moving avg')
ma100 =df.Close.rolling(100).mean()
ma200 =df.Close.rolling(200).mean()
fig= plt.figure(figsize=(12,6))
plt.plot(ma100)
plt.plot(ma200)
plt.plot(df.Close)
st.pyplot(fig)

#here i split data into training and testing 
data_Training = pd.DataFrame(df ['Close'][0:int(len(df)*0.70)])
data_Testing = pd.DataFrame(df ['Close'][int(len(df)*0.70) : int (len(df))])

from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler(feature_range=(0,1))
 
data_Training_array = scaler.fit_transform(data_Training)


#here i load my keras model

model = load_model('keras_model.h5')

#testing
past_100_days = data_Training.tail(100)
final_df = pd.concat([past_100_days, data_Testing], ignore_index=True)
input_data = scaler.fit_transform(final_df)

x_test = []
y_test = []

for i in range(100, input_data.shape[0]):
    x_test.append(input_data[i-100:i])
    y_test.append(input_data[i, 0])

x_test, y_test  = np.array(x_test), np.array(y_test) 
y_predicted = model.predict(x_test)
scaler = scaler.scale_

scaler_factor = 1 / scaler[0]
y_predicted = y_predicted * scaler_factor
y_test = y_test * scaler_factor

#final graph
st.subheader('Predictions VS original')
Fig2 = plt.figure(figsize=(12, 6))
plt.plot(y_test,'b', label = 'Original Price')
plt.plot(y_predicted,'r', label = 'Predicted Price')
plt.xlabel('Time')
plt.ylabel('price')
plt.legend()
st.pyplot(Fig2)