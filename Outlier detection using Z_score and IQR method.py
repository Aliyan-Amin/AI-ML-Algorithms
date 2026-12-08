#oulier detection using z-score and IQR Method

#Z-SCORE ---- formula =  Z = (x - mean) / strd deviation

from scipy.stats import zscore
import numpy as np

data = np.array([0, 45, 48, 50, 52, 49, 51, 47, 95])

z_score = zscore(data)

print("Z-Score: ", z_score)

outliers_using_zscore_method = data[np.abs(z_score) > 3]


print("Detected outliers using z score: ", outliers_using_zscore_method)


#outlier detection using IQR Method

Q1 = np.percentile(data, 25)
Q3 = np.percentile(data, 75)

IQR = Q3 - Q1

lower_outlier = Q1 - 1.5 * IQR
upper_outlier = Q3 + 1.5 * IQR

outliers_using_IQR_method = data[(data < lower_outlier) | (data > upper_outlier )]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR: ", IQR)
print("lower_outlier: ", lower_outlier)
print("upper_outlier: ", upper_outlier)
print("Detected outlier using IRQ: ",outliers_using_IQR_method)


import matplotlib.pyplot as plt

#Using IQR method to detect outlier
Q1 = np.percentile(data, 25)
Q3 = np.percentile(data, 75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR 
upper = Q3 + 1.5 * IQR

outliers = data[(data < lower) | (data > upper)]

print("Q1: ",Q1)
print("Q3: ",Q3)
print("IQR:",IQR)
print("LOwer:" , lower)
print("Upper: ", upper)
print("Outliers:",outliers)

plt.boxplot(data, vert=False)
plt.title("OUTLIERS DETECTION USING BOX PLOT")
plt.ylabel("Values")
plt.show()

plt.hist(data, edgecolor='blue')
plt.title("Histogram for outlier detection")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()

#how to handle outliers------ 5 method----one is replace outliers with median value
median = np.median(data)

outliers_remove = (data < lower_outlier) | (data > upper_outlier)

data[outliers_remove] = median

print(data)





