#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_2_reviewCV.csv")

#cek kondisi data sebelum menghapus reply content
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#cek kolom reply content
print(df["replyContent"].head())
print()

#menghapus kolom reply content
df = df.drop(columns=["replyContent"])

#validasi hapus kolom reply content
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_3_replycontent.csv", index=False)