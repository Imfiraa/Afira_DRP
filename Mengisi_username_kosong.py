#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_5_appver.csv")

#cek kondisi data sebelum mengisi username kosong
print(df.shape)
print()

df.info()
print()

#cek banyaknya yang kosoong
print(df.isna().sum())
print()

#mengisi username yang kosong
df["userName"]=df["userName"].fillna("Anonim")

#validasi setelah mengisi bagian yang kosong
print(df["userName"].head())
print()

print(df.shape)
print()

df.info()
print()

print(df.isna().sum())
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_6_username.csv", index=False)