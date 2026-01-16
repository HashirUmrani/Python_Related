import numpy as np 
import pandas as pd # type: ignore
import matplotlib.pyplot as plt  # type: ignore

# Mock data for example (CPU usage in %)
data = [50, 52, 48, 49, 51, 300, 47, 49, 50, 53, 48, 52, 500]  # 300 and 500 are outliers

df = pd.DataFrame(data, columns=['Usage'])

mean = df['Usage'].mean()
std = df['Usage'].std()

print("Mean:", mean)
print("Standard Deviation:", std)

df['z_score'] = (df['Usage'] - mean) / std
threshold = 3  # Commonly used threshold

df['anomaly'] = df['z_score'].apply(lambda x: 'Yes' if abs(x) > threshold else 'No')

print(df)

#visualizing the data 

plt.figure(figsize=(10,5))
plt.plot(df['Usage'], label='Data')
plt.scatter(df[df['anomaly']=='Yes'].index, df[df['anomaly']=='Yes']['Usage'], color='red', label='Anomalies')
plt.legend()
plt.title("Anomaly Detection using Z-score")
plt.xlabel("Time/Index")
plt.ylabel("Usage")
plt.grid(True)
plt.show()
