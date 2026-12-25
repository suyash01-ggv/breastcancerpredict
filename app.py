import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import math
from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/")
def loadPage():
    return render_template('home.html',query="")

@app.route("/", methods=['POST'])
def cancerprediction():
    df = pd.read_csv('dataset/breast-cancer-data.csv')

    inputQuery1=request.form['radius_mean']
    inputQuery2=request.form['texture_mean']
    inputQuery3=request.form['perimeter_mean']
    inputQuery4=request.form['smoothness_mean']
    inputQuery5=request.form['compactness_mean']

    df['diagnosis'] = df['diagnosis'].map({'B':0, 'M':1})

    features = ['radius_mean','texture_mean','perimeter_mean','smoothness_mean','compactness_mean']
    X = df[features]
    y = df.diagnosis

    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

    model = RandomForestClassifier(n_estimators=500,n_jobs=1,random_state=42)
    model.fit(X_train,y_train)

    prediction = model.predict(X_test)

    data = [[inputQuery1,inputQuery2,inputQuery3,inputQuery4,inputQuery5]]

    new_df = pd.DataFrame(data, columns=['radius_mean','texture_mean','perimeter_mean','smoothness_mean','compactness_mean'])

    single = model.predict(new_df)

    proba = model.predict_proba(new_df)[:,1]

    if single[0]==1:
      output1 = "the patient is diagnosed with breast cancer"
      output2 = "confidence: {}".format(proba*100)
    else:
      output1 = "the patient is not diagnosed with breast cancer"
      output2 = ""

    return render_template('home.html',query1=request.form['radius_mean'],query2=request.form['texture_mean'],query3=request.form['perimeter_mean'],query4=request.form['smoothness_mean'],query5=request.form['compactness_mean'],output=output1,prediction=output2)




   



    
app.run()