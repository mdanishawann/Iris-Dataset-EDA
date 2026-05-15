import pandas as pd
import matplotlib.pyplot as mlp
df = pd.read_csv("IRIS.csv")

print(df.head(20))
print("\n\n")

print(df.info())
print("\n\n")

print(df.describe())

x= df["sepal.length"]
y= df["petal.length"]

#mlp.scatter(x,y, s=4,c="red")
df.boxplot()
mlp.show()

