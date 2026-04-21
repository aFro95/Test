import pandas as pd

df = pd.read_excel("../data", sheet_name="Test List", header=2)

print("INDEX | COLUMN NAME")
for i, col in enumerate(df.columns):
    print(i, "|", col)
