
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Customer dataset
data = {
    "spending": [100000, 90000, 5000, 8000, 50000, 45000],
    "visits": [20, 18, 2, 3, 10, 9]
}

df = pd.DataFrame(data)

# Scale features
scaler = StandardScaler()
X = scaler.fit_transform(df)

# Create K-Means model
model = KMeans(n_clusters=3, random_state=42, n_init=10)

# Assign clusters
df["cluster"] = model.fit_predict(X)

print(df)
