import numpy as np
import pandas as pd
from sklearn.cluster import KMeans 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import warnings

warnings.filterwarnings("ignore")

print("1. Loading dataset 'dataset/data - data.csv'...")
data = pd.read_csv("dataset/data - data.csv")

x = data.drop(['label'], axis=1).values
y = data['label']

print("2. Running KMeans Clustering (4 clusters)...")
km = KMeans(n_clusters=4, init="k-means++", max_iter=2000, n_init=10, random_state=0)
y_means = km.fit_predict(x)

y_means_df = pd.DataFrame(y_means, columns=['cluster'])
z = pd.concat([y_means_df, y], axis=1)

for i in range(4):
    print(f"   Cluster {i+1} crops:", z[z['cluster']==i]['label'].unique())

print("\n3. Splitting dataset into Training and Testing sets (80/20)...")
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=0)

print("4. Training Logistic Regression Model...")
model = LogisticRegression()
model.fit(x_train, y_train)

print("\n--- Model Evaluation ---")
y_pred = model.predict(x_test)
cr = classification_report(y_test, y_pred)
print(cr)

print("\n--- Making a Sample Prediction ---")
sample_input = np.array([[20, 7, 10, 30, 90, 7, 100]]) # N, P, K, temp, hum, ph, rainfall
y_pred_sample = model.predict(sample_input)
print(f"Prediction for input {sample_input[0]}: {y_pred_sample[0]}")
