import pandas as pd
import mysql.connector
from datetime import datetime
import os

CSV_PATH = os.path.expanduser("~/Downloads/netflix_clean.csv")
DB_CONFIG = {"host":"127.0.0.1","user":"root","password":"groot123","database":"NetflixStreaming"}

print("="*60)
print("NETFLIX ETL PIPELINE")
print("="*60)
df = pd.read_csv(CSV_PATH)
print(f"\n[1/6] CSV loaded: {len(df)} records, {len(df.columns)} columns")
print(f"\n[2/6] DATA QUALITY REPORT")
print(f"{'Column':<20} {'Nulls':>8} {'Total':>8} {'Error %':>10}")
print("-"*50)
for col in df.columns:
    nulls=df[col].isnull().sum(); total=len(df); pct=(nulls/total)*100
    print(f"{col:<20} {nulls:>8} {total:>8} {pct:>9.1f}%{' !!' if pct>0 else ' OK'}")
print(f"\n[3/6] Transforming...")
def parse_date(val):
    if pd.isna(val) or str(val).strip()=="": return None
    try: return datetime.strptime(str(val).strip(),"%B %d, %Y").date()
    except:
        try: return datetime.strptime(str(val).strip(),"%Y-%m-%d").date()
        except: return None
df["date_parsed"]=df["date_added"].apply(parse_date)
df["yr"]=df["date_parsed"].apply(lambda x:x.year if x else None)
df["mo"]=df["date_parsed"].apply(lambda x:x.month if x else None)
if "duration_value" not in df.columns:
    ds=df["duration"].str.extract(r"(\d+)\s+(.*)")
    df["duration_value"]=pd.to_numeric(ds[0],errors="coerce")
    df["duration_unit"]=ds[1].str.strip()
    df.loc[df["duration_unit"]=="Seasons","duration_unit"]="Season"
df["director"]=df["director"].fillna("Unknown")
df["cast"]=df["cast"].fillna("Unknown")
df["country"]=df["country"].fillna("Unknown")
df["rating"]=df["rating"].fillna("Unrated")
print("   Done")
print(f"\n[4/6] Connecting to MySQL...")
conn=mysql.connector.connect(**DB_CONFIG)
cursor=conn.cursor()
print("   Connected")
print(f"\n[5/6] Inserting data...")
print("   -> content...")
cc=0
for _,r in df.iterrows():
    try:
        cursor.execute("INSERT INTO content (content_id,type,title,director,cast_members,description,date_added,year_added,month_added,release_year,rating,duration_value,duration_unit) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
        (str(r["show_id"]),str(r["type"]),str(r["title"]),str(r.get("director","Unknown")),str(r.get("cast","Unknown")),
        str(r.get("description","")) if pd.notna(r.get("description")) else None,
        r["date_parsed"],
        int(r["yr"]) if pd.notna(r.get("yr")) else None,
        int(r["mo"]) if pd.notna(r.get("mo")) else None,
        int(r["release_year"]),str(r.get("rating","Unrated")),
        int(r["duration_value"]) if pd.notna(r.get("duration_value")) else None,
        str(r["duration_unit"]) if pd.notna(r.get("duration_unit")) else None))
        cc+=1
    except Exception as e: print(f"   Error {r['show_id']}: {e}")
conn.commit()
print(f"   content: {cc} records")
print("   -> genre...")
gs=set()
for g in df["listed_in"].dropna():
    for i in str(g).split(","): 
        c=i.strip()
        if c: gs.add(c)
for gn in sorted(gs): cursor.execute("INSERT INTO genre (genre_name) VALUES(%s)",(gn,))
conn.commit()
print(f"   genre: {len(gs)} genres")
print("   -> content_genre...")
cursor.execute("SELECT genre_id,genre_name FROM genre")
gm={n:i for i,n in cursor.fetchall()}
cgc=0
for _,r in df.iterrows():
    for g in str(r["listed_in"]).split(","):
        g=g.strip()
        if g in gm:
            try: cursor.execute("INSERT INTO content_genre VALUES(%s,%s)",(str(r["show_id"]),gm[g])); cgc+=1
            except: pass
conn.commit()
print(f"   content_genre: {cgc} relationships")
print("   -> country...")
cs=set()
for c in df["country"].dropna():
    for i in str(c).split(","):
        cl=i.strip()
        if cl: cs.add(cl)
for cn in sorted(cs): cursor.execute("INSERT INTO country (country_name) VALUES(%s)",(cn,))
conn.commit()
print(f"   country: {len(cs)} countries")
print("   -> content_country...")
cursor.execute("SELECT country_id,country_name FROM country")
cm={n:i for i,n in cursor.fetchall()}
ccc=0
for _,r in df.iterrows():
    for c in str(r["country"]).split(","):
        c=c.strip()
        if c in cm:
            try: cursor.execute("INSERT INTO content_country VALUES(%s,%s)",(str(r["show_id"]),cm[c])); ccc+=1
            except: pass
conn.commit()
print(f"   content_country: {ccc} relationships")
print(f"\n[6/6] VERIFICATION")
print("="*60)
for t in ["content","genre","content_genre","country","content_country"]:
    cursor.execute(f"SELECT COUNT(*) FROM {t}")
    print(f"   {t:<20} {cursor.fetchone()[0]:>8} records")
cursor.close(); conn.close()
print(f"\n{'='*60}")
print("ETL COMPLETE")
print("="*60)
