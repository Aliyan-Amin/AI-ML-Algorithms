import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random
import math

#initial given points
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
#print(given_points)

#No of clusters K = 3

K = 3
initial_centriods = random.sample(given_points.tolist(), K)
   

print(initial_centriods)

#calculating euclidean distance from each points to each centriods


def calculating_distance(initial_centriods, given_points):
    cluster1 = []
    cluster2 = []
    cluster3 = []
    
    for point in given_points:
        
        distances = []
        
        for centriods in initial_centriods:
            distance = math.sqrt((point[0] - centriods[0])**2 + 
                                (point[1] - centriods[1])**2)
                                
            distances.append(distance)

        closect_centriod = distances.index(min(distances))
        
        if closect_centriod == 0:
            cluster1.append(point)
            
        elif closect_centriod == 1:
            cluster2.append(point)
        
        else:
            cluster3.append(point)
    
    
    return cluster1, cluster2, cluster3
    
    
    

C1, C2, C3 = calculating_distance(initial_centriods, given_points)
print("Cluster 1:", C1)
print("Cluster 2:", C2)
print("Cluster 3:", C3)










