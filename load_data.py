import pandas as pd, sqlite3, glob, os

conn = sqlite3.connect("olist.db")
# Raw CSVs ship gzip-compressed (data/*.csv.gz); pandas decompresses them on read.
for path in sorted(glob.glob("data/*.csv.gz") + glob.glob("data/*.csv")):
    name = os.path.basename(path).replace("olist_", "").replace("_dataset", "").replace(".gz", "").replace(".csv", "")
    df = pd.read_csv(path)
    df.to_sql(name, conn, if_exists="replace", index=False)
    print(f"loaded {name}: {len(df):,} rows")
conn.close()
