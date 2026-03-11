#for data manipulation
import numpy as numpy
import pandas as pd

#for data visualisation
import matplotlib.pyplot as plt
import seaborn as sns

#for interactive analysis
from ipywidgets import interact

import warnings
warnings.filterwarnings("ignore")
# --- 
data=pd.read_csv("dataset\data - data.csv")
print (data)
# --- 
sns.heatmap(data.isnull(), cmap= "Oranges")
# --- 
print(data[(data['temperature']>30) & (data['humidity']>50)]['label'].unique())
# --- 
print(data[(data['temperature']<20) & (data['humidity']<50)]['label'].unique())
# --- 
print(data[(data['rainfall']>200) & (data['humidity']>40)]['label'].unique())
# --- 
@interact
def summary(crops=list(data['label'].value_counts().index)):
  x=data[data['label']==crops]
  #print(x)
  print("Minimum Nitrogen Required=",x['N'].min())
  print("Average Nitrogen Required=",x['N'].mean())
  print("Maximum Nitrogen Required=",x['N'].max())
  print("----------------------------------------------------------")
  print("Minimum Potassium Required=",x['K'].min())
  print("Average Potassium Required=",x['K'].mean())
  print("Maximum Potassium Required=",x['K'].max())
  print("----------------------------------------------------------")
  print("Minimum Phosphorous Required=",x['P'].min())
  print("Average Phosphorous Required=",x['P'].mean())
  print("Maximum Phosphorous Required=",x['P'].max())
  print("----------------------------------------------------------")
  print("Minimum Temperature Required=",x['temperature'].min())
  print("Average Temperature Required=",x['temperature'].mean())
  print("Maximum Temperature Required=",x['temperature'].max())
  print("----------------------------------------------------------")
  print("Minimum Rainfall Required=",x['rainfall'].min())
  print("Average Rainfall Required=",x['rainfall'].mean())
  print("Maximum Rainfall Required=",x['rainfall'].max())
  print("----------------------------------------------------------")
  print("Minimum Humidity Required=",x['humidity'].min())
  print("Average Humidity Required=",x['humidity'].mean())
  print("Maximum Humidity Required=",x['humidity'].max())
  print("----------------------------------------------------------")
  print("Minimum PH-level Required=",x['ph'].min())
  print("Average PH-level Required=",x['ph'].mean())
  print("Maximum PH-level Required=",x['ph'].max())
  print("----------------------------------------------------------")
# --- 
plt.subplot(3,5,1)
sns.histplot(data['N'],color="yellow")
plt.xlabel("Nitrogen")
# plt.grid()
plt.show()
# --- 
plt.subplot(3,5,1)
sns.histplot(data['P'],color="orange")
plt.xlabel("Phosphorous")
plt.show()
# --- 
plt.subplot(3,5,1)
sns.histplot(data['K'],color="blue")
plt.xlabel("Potassium")
plt.show()
# --- 
plt.subplot(3,5,1)
sns.histplot(data['ph'],color="yellow")
plt.xlabel("PH Value")
plt.show()
# --- 
plt.subplot(3,5,1)
sns.histplot(data['rainfall'],color="maroon")
plt.xlabel("Rainfall")
plt.show()
# --- 
plt.subplot(3,5,1)
sns.histplot(data['temperature'],color="aqua")
plt.xlabel("Temperature")
plt.show()
# --- 
plt.subplot(3,5,1)
sns.histplot(data['humidity'],color="purple")
plt.xlabel("Humidity")
plt.show()
# --- 
from pandas.core.common import random_state
from sklearn.cluster import KMeans 

x=data.drop(['label'], axis=1)
x=x.values
wcss=[]

for i in range(1,11):
  km=KMeans(n_clusters=i, init="k-means++", max_iter=2000, n_init=10, random_state=0)
  km.fit(x)
  wcss.append(km.inertia_)

plt.plot(range(1,11), wcss)
plt.show()  
# --- 
# cluster
km=KMeans(n_clusters=4, init="k-means++", max_iter=2000, n_init=10, random_state=0)
y_means=km.fit_predict(x)

a=data['label']
y_means=pd.DataFrame(y_means)
z=pd.concat([y_means, a], axis=1)

z=z.rename(columns={0:'cluster'})

print("Cluster 1", z[z['cluster']==0]['label'].unique())
print("Cluster 2", z[z['cluster']==1]['label'].unique())
print("Cluster 3", z[z['cluster']==2]['label'].unique())
print("Cluster 4", z[z['cluster']==3]['label'].unique())
# --- 
# collecting y data
y=data['label']
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test=train_test_split(x, y, test_size=0.2, random_state=0)
# --- 
from sklearn.linear_model import LogisticRegression

model= LogisticRegression()
model.fit(x_train, y_train)
y_pred=model.predict(numpy.array([[20, 7, 10, 30, 90, 7, 100]]))

print(y_pred)
# --- 
# Data accuracy
y_pred=model.predict(x_test)
from sklearn.metrics import classification_report
cr=classification_report(y_test, y_pred)
print(cr)
# --- 
from sklearn.metrics import confusion_matrix
cm=confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True)
plt.tight_layout()