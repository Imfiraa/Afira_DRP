#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "duolingo_reviews_20250410_214632.csv")

print(df.shape)
print()

print(df.head())
print()

#cek kesehatan data
df.info()
print()

print(df.isna().sum())
print()

#cek duplicate
print("jumlah data duplicate",df.duplicated().sum())
print()

#cek id duplicate
print("reviewId duplicate", df["reviewId"].duplicated().sum())
print()

#cek rating
print(df["score"].value_counts().sort_index())
print()

#cek thumbsUp
print(df["thumbsUpCount"].describe())
print()

#cek tanggal
print("review dari tanggal ",df["at"].min(),"sampai",df["at"].max())
print()

#cek kesamaan reviewcreatedver dan appversion
sama = (df["reviewCreatedVersion"]==df["appVersion"]).sum()
print("Jumlah versi yang sama",sama)
print()

#cek versi reviewCreatedVersion
print("versi reviewCreatedVersion", df["reviewCreatedVersion"].nunique())
print(df["reviewCreatedVersion"].value_counts())
print()

#cek versi app
print("versi app", df["appVersion"].nunique())
print(df["appVersion"].value_counts())
print()

#cek isi review
print(df["content"].head())
print()

#cek riview ID
print(df["reviewId"].head())
print()

#cek username
print(df["userName"].head())
print()

#cek userimage
print(df["userImage"].head())
print()

#cek reply isi riview
print(df["replyContent"].head())
print()

#cek replied at
print(df["repliedAt"].head())