#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "duolingo_reviews_20250410_214632.csv")

#cek kondisi data sebelum menghapus userimage
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#cek kolom userimage
print(df["userImage"].head())
print()

#menghapus kolom userimage
df = df.drop(columns=["userImage"])

#validasi hapus kolom userimage
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_1_userimage.csv", index=False)