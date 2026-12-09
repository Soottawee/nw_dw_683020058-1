import sys
import duckdb

sql = sys.argv[1]
con = duckdb.connect("northwind.duckdb", read_only=True)
res = con.execute(sql)
cols = [desc[0] for desc in res.description]
rows = res.fetchall()
print(cols)
for r in rows:
    print(r)
print(f"Total: {len(rows)} rows")
con.close()
