#import library yang dibutuhkan
import pandas as pds
from pathlib import Path

#membaca data mentah
df = pds.read_csv(Path("Data") / "data_bersih_6_username.csv")

#cek type pada bagian At
df.info()
print()

#mengubah type pada bagian At
df["at"]=pds.to_datetime(df["at"])

#validasi perubahan type
print("review dari tanggal ",df["at"].min(),"sampai",df["at"].max())
print()

print(df["at"].head())
print()

df.info()
print()

#simpan hasil
df.to_csv(Path("Data") / "data_bersih_7_typeAt.csv", index=False)