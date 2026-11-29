#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_7_typeAt.csv")
df["at"]=pds.to_datetime(df["at"])

#cek data
print(df.shape)
print()

print(df.head())
print()

#cek kondisi data
df.info()
print()

print(df.isna().sum())
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_final.csv", index=False)