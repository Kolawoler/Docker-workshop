import os
import sys
import pandas as pd




print(sys.argv[0])


print("arguments", sys.argv)

month = sys.argv[1]

print (f" the current month is {month} ")




df = pd.DataFrame({"name":['Ade', "segun", "Bimbo"], "Age" : [23, 34, 31], "month" : [month]*3 })
print(df)

df.to_parquet(f"sample_file.parquet") 







