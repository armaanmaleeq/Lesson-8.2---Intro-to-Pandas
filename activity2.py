import pandas as pd
import numpy as np

exam_data = {
    'Name' : ['Arman', 'Baezid', 'Ehab', 'Rasel', 'Abid', 'Imroz', 'Chandan', 'Surjo', 'Sujoy', 'Tazim'],
    'Score' : [15, 13.5, 11, np.nan, 10.5, 9, np.nan, 11.5, 6.5, 13],
    'Attempts' : [1, 3, 2, 0, 3, 2, 1, 2, 3, 1],
    'Qualify' : ['y','y','y','n','y','n','n','y','n','y']
}
labels = ['a','b','c','d','e','f','g','h','i','j']

df = pd.DataFrame(exam_data, index=labels)

# Original Data
print("\nOriginal Data:\n")
print(df)

# Data Info
print("\n\nSummary of the basic information about this DataFrame and its data:\n")
print(df.info())

# Raplacing NaN values with 0
df_dropped = df.dropna()
print("\n\nData with dropped value:\n")
print(df_dropped.to_string())

# Raplacing NaN values with 0
df_filled = df.fillna(0)
print("\n\nData with filled value:\n")
print(df_filled.to_string())
print()