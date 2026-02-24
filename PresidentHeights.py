import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns   
sns.set()

data = pd.read_csv('dataset/president_heights.csv')
print(data.head())

heights = np.array(data['height(cm)'])
print(heights)

print('mean height: ', heights.mean())
print('standard deviation: ', heights.std())
print('maximum height: ', heights.max())
print('minimum height: ', heights.min())

print('25th percentil:',np.percentile(heights,25))
print('median:',np.median(heights))
print('75th percentile:',np.percentile(heights, 75))

plt.hist(heights)
plt.title('Height of Presidents USA')
plt.xlabel("heights(cm)")
plt.ylabel('number')
plt.show()