"""Shared by the build-along scripts: where the constructed CSV files live, and a version header."""
import os, sys
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
def header(title):
    import duckdb
    print("# %s" % title)
    print("# constructed Kettle & Co rows (materials/data); python %s, duckdb %s" % (sys.version.split()[0], duckdb.__version__))
def con():
    import duckdb
    c = duckdb.connect()
    # nullstr keeps empty cells as empty strings: AppsFlyer writes organic as an empty media_source, not as NULL
    for t in ("installs", "in_app_events", "touches", "store_downloads", "cost"):
        c.execute("CREATE VIEW %s AS SELECT * FROM read_csv('%s', header=true, all_varchar=true, nullstr='<null>')" % (t, os.path.join(DATA, t + ".csv").replace("'", "''")))
    return c
def show(c, sql, title=None):
    if title: print("\n-- " + title)
    r = c.execute(sql)
    cols = [d[0] for d in r.description]
    rows = r.fetchall()
    w = [max(len(str(x)) for x in [cols[i]] + [row[i] for row in rows]) for i in range(len(cols))]
    print("  ".join(str(cols[i]).ljust(w[i]) for i in range(len(cols))))
    for row in rows:
        print("  ".join(str(row[i]).ljust(w[i]) for i in range(len(cols))))
    return rows
