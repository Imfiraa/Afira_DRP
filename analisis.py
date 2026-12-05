#Langkah 0 - Pemetaan kolom
#waktu : at
#angka : score, thumbsUpCount
#kategori : appVersion, score
#identitas : reviewId, userName

#Langkah 1 - Membaca data bersih
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path("Data")/"data_bersih_final.csv", parse_dates=["at"])
print(df.shape)
print()
print(df.dtypes)
print()

#Langkah 2 - Kolom turunan dari tanggal
tgl = df["at"]
df["tahun"] = tgl.dt.year
df["bulan"] = (tgl.dt.to_period("M").dt.strftime("%Y-%m"))
df["nama_hari"] = tgl.dt.day_name()

#Langkah 3 - KPI
#pertanyaan KPI : total ulasan, rata-rata rating, total thumbsUp, rasio ulasan positif (bintang 4-5), rasio ulasan negatif (bintang 1-2)
jumlah_ulasan = df["reviewId"].nunique()
rataan_rating = df["score"].mean()
total_thumbsUp = df["thumbsUpCount"].sum()
rasio_positif = (df["score"]>=4).mean()
rasio_negatif = (df["score"]<=2).mean()

print(f"Jumlah Ulasan : {jumlah_ulasan:,}")
print(f"Rata-rata rating : {rataan_rating:.2f}")
print(f"Total Likes : {total_thumbsUp:,}")
print(f"Rasio review positif : {rasio_positif:.1%}")
print(f"Rasio review negatif : {rasio_negatif:.1%}")

#simpan langkah 3 ke csv
tabel_kpi = pd.DataFrame({"jumlah_ulasan": [jumlah_ulasan],"rataan_rating": [round(rataan_rating, 2)], "total_thumbsUp": [total_thumbsUp], "rasio_positif": [round(rasio_positif*100,1)], "rasio_negatif": [round(rasio_negatif*100,1)]})
tabel_kpi.to_csv(Path("Analisis_data")/"KPI_1.csv",index=False)

#Langkah 4 - GroupBy
#score
rating = (df.groupby("score", as_index=False).agg(jumlah_ulasan=("reviewId","count"),total_likes=("thumbsUpCount","sum"),rerata_likes=("thumbsUpCount","mean"),).sort_values("score",ascending=True))
print("\nGroup score: ")
print(rating)
rating.to_csv(Path("Analisis_data")/"Group_rating_2.csv",index=False)

#Appversion
Appver = (df.groupby("appVersion", as_index=False).agg(jumlah_ulasan=("reviewId","count"),rerata_rating=("score", "mean"),rerata_likes=("thumbsUpCount","mean"),total_likes=("thumbsUpCount","sum"),).sort_values("jumlah_ulasan",ascending=False))
print("\nGroup Top 5 app version: ")
print(Appver.head())
Appver.to_csv(Path("Analisis_data")/"Group_AppVer_3.csv",index=False)

#Langkah 5 - Tren, pertumbuhan, Pivot-table, peringkat dan porsi
#tren
Tren_bulan = (df.groupby("bulan",as_index=False).agg(jumlah_ulasan=("reviewId","count"),rerataan_rating=("score","mean"),).sort_values("bulan",ascending=True))
print("\nTren Bulanan:")
print(Tren_bulan)
Tren_bulan.to_csv(Path("Analisis_data")/"Tren_bulanan_4.csv",index=False)

#Ulasan top
ulasan = df.nlargest(5, "thumbsUpCount")[["userName","score","appVersion","at","thumbsUpCount","content"]]
print("\nTop 5 Ulasan teratas:")
print(ulasan[["userName","score","appVersion","at","thumbsUpCount","content"]])
ulasan.to_csv(Path("Analisis_data")/"Top5_ulasan_5.csv",index=False)


