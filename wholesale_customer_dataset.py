import numpy as np
import matplotlib.pyplot as plt 
import pandas as pd

#Loading the data
url="https://drive.google.com/file/d/1yDhLUJoB-Z69OL2Ad7tvm_0Gt6Dh2a5o/view?usp=drive_link"
url='https://drive.google.com/uc?id=' + url.split('/')[-2]

data=pd.read_csv(url)
print(data.head())


print(f"number of rows: {data.shape[0]}\nnumber of columns: {data.shape[1]}")
print(data.info())


#checking for null values
print(data.isnull().sum())

# Convert all column names to lowercase
data.columns = data.columns.str.lower()

data.columns