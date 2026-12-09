import os
import joblib
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline

os.makedirs("outputs", exist_ok=True)

data = load_breast_cancer()
X = data.data

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

inertias = []

for k in range(1, 11):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X_scaled)
    inertias.append(model.inertia_)

plt.plot(range(1, 11), inertias, marker="o")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.title("K-Means Elbow Method")
plt.xticks(range(1, 11))
plt.tight_layout()
plt.savefig("outputs/elbow_method.png")
plt.close()

kmeans_pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("kmeans", KMeans(n_clusters=2, random_state=42, n_init=10))
])

kmeans_pipeline.fit(X)

joblib.dump(kmeans_pipeline, "models/kmeans_model.joblib")

print("K-Means clustering completed!")
print("Elbow graph saved in outputs folder.")
print("K-Means model saved successfully.")
