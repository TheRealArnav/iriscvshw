import pandas as pd

file = pd.read_csv(r"C:\DataScience\iris.csv")

file.info()

print(file.shape)

print(file["sepal_length"].mean())

print(file["species"].value_counts())

print(file.tail(8))

print(file[file["species"] == "setosa"])

#print(file[file["petal_length"] > file["petal_length"].mean()] [[["petal_length","petal_width"]]])


print(file[file['petal_length'] > file["petal_length"].mean()][['petal_length', 'petal_width']])


file["species_number"] = file["species"].replace({"setosa":1,"virginica":2,"versicolor":3})
print(file.head(10))





sorted_file = file.sort_values(by = "petal_length")
print(sorted_file)


# print(file[["petal_length","sepal_length","petal_width","sepal_width"]].mean())
# print(file[["petal_length","sepal_length","petal_width","sepal_width"]].min())
# print(file[["petal_length","sepal_length","petal_width","sepal_width"]].max())

print(file.agg({"petal_length":["mean","min","max"],"petal_width":["mean","min","max"],"sepal_length":["mean","min","max"],"sepal_width":["mean","min","max"]}))

group = file.groupby(by = "species")[["petal_length","petal_width","sepal_length","sepal_width"]].mean()
print(group)


file["species"] = file["species"].str.upper()
print(file["species"])








