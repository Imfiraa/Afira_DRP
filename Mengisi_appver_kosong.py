#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_4_repliedAt.csv")

#cek kondisi data sebelum mengisi app version kosong
print(df.shape)
print()

df.info()
print()

#cek banyaknya yang kosoong
print(df.isna().sum())
print()

print("versi app", df["appVersion"].nunique())
print(df["appVersion"].value_counts())
print()

#mengisi app version yang kosong
df["appVersion"]=df["appVersion"].fillna("Tidak diketahui")

#validasi setelah mengisi bagian yang kosong
print("versi app", df["appVersion"].nunique())
print(df["appVersion"].value_counts())
print()

print(df.shape)
print()

df.info()
print()

print(df.isna().sum())
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_5_appver.csv", index=False)