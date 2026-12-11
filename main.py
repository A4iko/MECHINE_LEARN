from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "data_mahasiswa.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

data = pd.read_csv(DATASET_PATH)

features = [
    "study_hours",
    "attendance",
    "assignments_completed",
    "previous_score",
    "exam_score"
]

X = data[features].copy()
X = X.fillna(X.median())

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

scores = []
cluster_range = range(2, 7)

for k in cluster_range:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = model.fit_predict(X_scaled)
    scores.append(model.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(list(cluster_range), scores, marker="o")
plt.title("Elbow Method")
plt.xlabel("Jumlah Cluster")
plt.ylabel("Inertia")
plt.xticks(list(cluster_range))
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "elbow_method.png", dpi=150)
plt.close()

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
data["cluster"] = kmeans.fit_predict(X_scaled)

cluster_means = data.groupby("cluster")["exam_score"].mean().sort_values()
category_names = ["Performa Rendah", "Performa Sedang", "Performa Tinggi"]
category_map = {
    cluster_id: category_names[index]
    for index, cluster_id in enumerate(cluster_means.index)
}

data["kategori_performa"] = data["cluster"].map(category_map)

silhouette = silhouette_score(X_scaled, data["cluster"])

data.to_csv(OUTPUT_DIR / "hasil_clustering.csv", index=False)

summary = data.groupby("kategori_performa")[features].mean().round(2)
summary["jumlah_mahasiswa"] = data.groupby("kategori_performa").size()
summary.to_csv(OUTPUT_DIR / "ringkasan_cluster.csv")

plt.figure(figsize=(8, 5))
for category in category_names:
    part = data[data["kategori_performa"] == category]
    plt.scatter(
        part["study_hours"],
        part["exam_score"],
        label=category,
        alpha=0.75
    )

plt.title("Hasil Pengelompokan Performa Mahasiswa")
plt.xlabel("Jam Belajar per Hari")
plt.ylabel("Nilai Ujian")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "hasil_cluster.png", dpi=150)
plt.close()

print("PROSES CLUSTERING SELESAI")
print(f"Jumlah data: {len(data)}")
print(f"Silhouette Score: {silhouette:.3f}")
print("\nRingkasan cluster:")
print(summary)
print(f"\nFile hasil tersimpan di: {OUTPUT_DIR}")
