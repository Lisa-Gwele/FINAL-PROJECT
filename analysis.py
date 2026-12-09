"""
Builds summary.json from the seven CFPB Consumer Complaint Database exports.
Run:  python analysis.py  [folder holding the CSV files, default ./data]
The app reads summary.json only, never the raw rows.
"""
import sys, json, glob, os
import pandas as pd

FOLDER = sys.argv[1] if len(sys.argv) > 1 else "data"
FILES = sorted(glob.glob(os.path.join(FOLDER, "CCDB_Export_*.csv")))
PRODUCTS = ["Money transfer, virtual currency, or money service",
            "Checking or savings account", "Credit card"]
BUREAUS = "EXPERIAN|EQUIFAX|TRANSUNION"
R = "Company response to consumer"
CLOSED = ["Closed with explanation", "Closed with monetary relief",
          "Closed with non-monetary relief"]
MIN_GROUP = 3      # privacy: no figure about fewer than three
COLS = ["Complaint ID", "Date received", "Product", "Company", R,
        "Timely response?", "Tags"]

per_file, frames, ref = [], [], None
for f in FILES:
    df = pd.read_csv(f, low_memory=False)
    cols = list(df.columns)
    ref = ref or cols
    per_file.append({"file": os.path.basename(f), "rows": len(df),
                     "three_product_rows": int(df["Product"].isin(PRODUCTS).sum()),
                     "headers_match": cols == ref,
                     "first_date": str(pd.to_datetime(df["Date received"]).min().date()),
                     "last_date": str(pd.to_datetime(df["Date received"]).max().date())})
    frames.append(df[COLS])
m = pd.concat(frames, ignore_index=True)
assert len(m) == sum(p["rows"] for p in per_file)
assert not m["Complaint ID"].duplicated().any()

n_all = len(m)
s = m[m["Product"].isin(PRODUCTS)]
bur = s["Company"].str.contains(BUREAUS, case=False, na=False)
x = s[~bur].copy()
c = x[x[R].isin(CLOSED)].copy()
pct = lambda a, b: round(100 * a / b, 1)
share = lambda d, v: pct((d[R] == v).sum(), len(d))

out = {"meta": {
    "source": "CFPB Consumer Complaint Database, narratives archive (seven monthly exports)",
    "period": "1 Jan 2026 to 31 Aug 2026",
    "files": per_file,
    "rows_all_files": n_all,
    "filter_three_products": PRODUCTS,
    "rows_three_products": len(s),
    "bureau_rows_removed": int(bur.sum()),
    "rows_after_bureaus_removed": len(x),
    "closed_definition": CLOSED,
    "closed_rows": len(c),
    "min_group_size": MIN_GROUP,
    "firm": "typical mid-sized payments firm (unnamed, labelled typical)"}}

whole_closed = m[m[R].isin(CLOSED)]

out["whole_file"] = {
    "credit_reporting_share_pct": pct(
        (m["Product"] == "Credit reporting or other personal consumer reports").sum(),
        n_all
    ),
    "monetary_relief_pct_of_closed": share(
        whole_closed, "Closed with monetary relief"
    ),
    "any_relief_pct_of_closed": pct(
        whole_closed[R].isin(CLOSED[1:]).sum(),
        len(whole_closed)
    )
}

out["headline"] = {"explanation_only_pct": share(c, CLOSED[0]),
    "monetary_relief_pct": share(c, CLOSED[1]), "non_monetary_relief_pct": share(c, CLOSED[2]),
    "any_relief_pct": pct(c[R].isin(CLOSED[1:]).sum(), len(c)),
    "timely_yes_pct_of_slice_rows": pct((x["Timely response?"] == "Yes").sum(), len(x)),
    "timely_no_rows": int((x["Timely response?"] == "No").sum())}

def group(d, key):
    rows = []
    for k, g in d.groupby(key):
        if len(g) < MIN_GROUP: continue
        rows.append({"group": str(k), "closed": len(g),
            "explanation_only_pct": share(g, CLOSED[0]),
            "any_relief_pct": pct(g[R].isin(CLOSED[1:]).sum(), len(g))})
    return rows

out["by_product"] = group(c, "Product")
c["month"] = pd.to_datetime(c["Date received"]).dt.to_period("M").astype(str)
x["month"] = pd.to_datetime(x["Date received"]).dt.to_period("M").astype(str)
by_month = group(c, "month")
for row in by_month:
    row["in_progress"] = int(((x["month"] == row["group"]) & (x[R] == "In progress")).sum())
out["by_month"] = by_month

t = c["Tags"].fillna("None")
tags = []
for name, mask in [("Older American", t.str.contains("Older American")),
                   ("Servicemember", t.str.contains("Servicemember")), ("No tag", t == "None")]:
    d = c[mask]
    if len(d) >= MIN_GROUP:
        tags.append({"group": name, "closed": len(d), "explanation_only_pct": share(d, CLOSED[0])})
out["by_tag"] = tags

g = c.groupby("Company").agg(n=("Company", "size"), e=(R, lambda v: (v == CLOSED[0]).mean() * 100))
big = g[g.n >= 100]
bins = [(0, 60), (60, 80), (80, 90), (90, 100.01)]
out["company_spread"] = {
    "companies_with_closed": len(g), "hidden_fewer_than_3": int((g.n < MIN_GROUP).sum()),
    "companies_100_plus": len(big),
    "min_pct": round(big.e.min(), 1), "median_pct": round(big.e.median(), 1), "max_pct": round(big.e.max(), 1),
    "buckets": [{"range": f"{lo}-{min(hi,100)}%", "companies": int(((big.e >= lo) & (big.e < hi)).sum())} for lo, hi in bins],
    "note": "Companies are not named: the firm in this project is typical."}

json.dump(out, open("summary.json", "w"), indent=2)
print("wrote summary.json;", len(c), "closed rows;", out["headline"])
