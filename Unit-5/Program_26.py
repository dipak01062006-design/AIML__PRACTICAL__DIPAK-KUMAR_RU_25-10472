import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"Age": [22, 25, 30, 31, 42],
                   "Marks": [55, 62, 70, 81, 95]})

minmax = pd.DataFrame(MinMaxScaler().fit_transform(df), columns=df.columns)
standard = pd.DataFrame(StandardScaler().fit_transform(df), columns=df.columns)

print("Original:\n", df)
print("\nMin-Max scaled:\n", minmax.round(3))
print("\nStandardized:\n", standard.round(3))