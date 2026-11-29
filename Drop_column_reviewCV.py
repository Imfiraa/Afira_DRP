#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_1_userimage.csv")

#cek kesamaan reviewcreatedver dan appversion
print(df["appVersion"].head())
print()

print(df["reviewCreatedVersion"].head())
print()

sama = (df["reviewCreatedVersion"]==df["appVersion"]).sum()
print("Jumlah versi yang sama",sama)
print()

#karena sama persis, hapus salah satu kolom
#menghapus kolom review created version
df = df.drop(columns=["reviewCreatedVersion"])

#validasi hapus kolom review created version
print(df.shape)
print()

print(df.head())
print()

df.info()
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_2_reviewCV.csv", index=False)