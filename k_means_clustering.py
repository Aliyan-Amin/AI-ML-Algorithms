import numpy as np
import matplotlib.pyplot as plt
import random
import math

#Initial given points
given_points = np.array([
    [2, 3],
    [3, 12],
    [4, 15],
    [5, 14],
    [6, 18],
    [7, 20],
    [12, 35],
    [13, 38],
    [14, 40],
    [15, 42],
    [8, 25],
    [9, 28]
])

# Number of clusters
K = 3


#Step 1: Choosing random initial centroids
def choosing_random_initial_centriods(points, K):

    initial_centriods = random.sample(points.tolist(), K)

    return np.array(initial_centriods, dtype=float)


#Step 2: Calculating Euclidean distance
def calculating_distance(initial_centriods, given_points):

    cluster1 = []
    cluster2 = []
    cluster3 = []

    for p in given_points:

        distances = []

        for c in initial_centriods:

            distance = math.sqrt(
                (p[0] - c[0])**2 +
                (p[1] - c[1])**2
            )

            distances.append(distance)

        minimum_distance_index = distances.index(min(distances))

        if minimum_distance_index == 0:
            cluster1.append(p)

        elif minimum_distance_index == 1:
            cluster2.append(p)

        else:
            cluster3.append(p)

    return cluster1, cluster2, cluster3


#Step 3: Calculating new centroids
def new_centriod(cluster):

    x_sum = 0
    y_sum = 0

    for p in cluster:

        x_sum += p[0]
        y_sum += p[1]

    new_x = x_sum / len(cluster)
    new_y = y_sum / len(cluster)

    return [float(new_x), float(new_y)]


#Step 4 and 5: Repeat until centroids stop changing

# Select initial centroids only once
initial_centriods = choosing_random_initial_centriods(given_points, K)

iteration = 1

while True:

    print("\nIteration:", iteration)

    print("Old Centroids:", initial_centriods)

    #Assign points to clusters
    C1, C2, C3 = calculating_distance(initial_centriods, given_points)

    clusters = [C1, C2, C3]

    #Calculate new centroids
    NEW_CEN = []

    for i in range(K):

        #Handle empty clusters
        if len(clusters[i]) == 0:
            NEW_CEN.append(initial_centriods[i])

        else:
            NEW_CEN.append(new_centriod(clusters[i]))

    NEW_CEN = np.array(NEW_CEN)

    print("New Centroids:", NEW_CEN)

    # Compare old and new centroids
    if np.allclose(initial_centriods, NEW_CEN):
        print("\nCentroids stopped changing!")
        break

    #Update old centroids
    initial_centriods = NEW_CEN

    iteration += 1


# Final cluster assignment
C1, C2, C3 = calculating_distance(
    initial_centriods, given_points
)

print("\n========== FINAL RESULTS ==========")

print("Final Cluster 1:", C1)
print("Final Cluster 2:", C2)
print("Final Cluster 3:", C3)

print("\nFinal Centroids:")
print(initial_centriods)


# Step 6: Visualizing the clusters

plt.scatter(
    np.array(C1)[:, 0],
    np.array(C1)[:, 1],
    label="Cluster 1"
)

plt.scatter(
    np.array(C2)[:, 0],
    np.array(C2)[:, 1],
    label="Cluster 2"
)

plt.scatter(
    np.array(C3)[:, 0],
    np.array(C3)[:, 1],
    label="Cluster 3"
)

# Plot final centroids
plt.scatter(
    initial_centriods[:, 0],
    initial_centriods[:, 1],
    marker="X",
    s=200,
    label="Centroids"
)

plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("K-Means Clustering")

plt.legend()
plt.grid(True)
plt.show()
