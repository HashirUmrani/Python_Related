# Complete script to handle missing values in Iris dataset

import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.impute import KNNImputer

# Step 1: Load Iris dataset
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['species'] = iris.target

print("Original Dataset:")
print(df.head())

# Step 2: Introduce some missing values for demonstration
np.random.seed(0)
df.loc[np.random.randint(0, 150, 10), 'sepal length (cm)'] = np.nan
df.loc[np.random.randint(0, 150, 5), 'species'] = np.nan

print("\nMissing Values Before Handling:")
print(df.isnull().sum())

# Step 3: Handling Missing Values

# 3A. Numeric columns - Mean Imputation
numeric_cols = df.select_dtypes(include=np.number).columns
for col in numeric_cols:
    df[col].fillna(df[col].mean(), inplace=True)

# 3B. Categorical columns - Mode Imputation
categorical_cols = df.select_dtypes(exclude=np.number).columns
for col in categorical_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)

# 3C. Optional: Forward / Backward Fill
# df.fillna(method='ffill', inplace=True)
# df.fillna(method='bfill', inplace=True)

print("\nMissing Values After Handling (Mean/Mode Imputation):")
print(df.isnull().sum())

# Step 4: Optional - Advanced KNN Imputer for numeric columns
imputer = KNNImputer(n_neighbors=3)
df_knn = pd.DataFrame(imputer.fit_transform(df.iloc[:, :-1]), columns=iris.feature_names)
df_knn['species'] = df['species']  # Keep species column

print("\nDataset After KNN Imputation:")
print(df_knn.head())
