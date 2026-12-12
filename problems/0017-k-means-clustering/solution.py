


import numpy as np


def k_means_clustering(
    points: list[tuple[float, ...]],
    k: int,
    initial_centroids: list[tuple[float, ...]],
    max_iterations: int,
) -> list[tuple[float, ...]]:
    # Your code here

    for i in range(max_iterations):
        old = initial_centroids.copy()
        clusters = [[] for i in range(k)]

        def distance(point, centroid):
            return np.sqrt(sum((a-b)** 2 for a,b in zip(point, centroid)))

        for point in points:
            distances = [distance(point , c) for c in initial_centroids]
            closest = np.argmin(distances)
            clusters[closest].append(point)

        for j in range(k):
            if clusters[j]:
                initial_centroids[j] = tuple(np.mean(clusters[j], axis=0).tolist())

        if old == initial_centroids:
            break

    return initial_centroids
