import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

raw = pd.read_csv("data/Response_Time_Data.csv")

print(raw.head())
print(raw.shape)
print(raw.columns.tolist())
raw.info()

print(raw.isna().sum())
print(raw.describe(include="all"))
