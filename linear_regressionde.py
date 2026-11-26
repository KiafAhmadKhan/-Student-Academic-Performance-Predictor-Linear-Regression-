##________________________problem statement___________________________##
###Student-Academic-Performance-Predictor (As per there hours of study "During Exam Time")
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
data_X_Y = {'hours':[2,3,4,5,6,7,8,9,10],'studypercent':[50,55,62,70,75,80,85,90,95]}
df= pd.DataFrame(data_X_Y)
print(df) 
x=df[['hours']]
y=df[['studypercent']]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model1=LinearRegression() 
model1.fit(x_train,y_train)
user_input=float(input("Enter the number of hours you studied: "))
prediction=model1.predict([[user_input]])
print(f"Predicted study percentage for {user_input} hours of study is: {prediction[0][0]:.2f}%")