#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_3_replycontent.csv")

#cek kondisi data sebelum menghapus replied at
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#cek kolom replied at
print(df["repliedAt"].head())
print()

#menghapus kolom replied at
df = df.drop(columns=["repliedAt"])

#validasi hapus kolom replied at
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_4_repliedAt.csv", index=False)