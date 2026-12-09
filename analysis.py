
"""
Builds summary.json from the seven CFPB Consumer Complaint Database exports.
Run: python analysis.py [folder holding the CSV files, default ./data]
The app reads summary.json only, never the raw rows.
"""

import sys
import json
import glob
import os
import pandas as pd

FOLDER = sys.argv[1] if len(sys.argv) > 1 else "data"

FILES = sorted(glob.glob(os.path.join(FOLDER, "CCDB_Export_*.csv")))

PRODUCTS = [
    "Money transfer, virtual currency, or money service",
    "Checking or savings account",
    "Credit card"
]

BUREAUS = "EXPERIAN|EQUIFAX|TRANSUNION"

R = "Company response to consumer"

CLOSED = [
    "Closed with explanation",
    "Closed with monetary relief",
    "Closed with non-monetary relief"
]

MIN_GROUP = 3  # Do not publish group figures for fewer than three records.

COLS = [
    "Complaint ID",
    "Date received",
    "Product",
    "Company",
    R,
    "Timely response?",
    "Tags"
]


# --------------------------------------------------
# 1. Load and validate the source files
# --------------------------------------------------

if not FILES:
    raise FileNotFoundError(
        f"No files matching 'CCDB_Export_*.csv' were found in: {FOLDER}"
    )

per_file = []
frames = []
ref = None

for f in FILES:
    df = pd.read_csv(f, low_memory=False)

    missing = [col for col in COLS if col not in df.columns]
    if missing:
        raise ValueError(
            f"{os.path.basename(f)} is missing required columns: {missing}"
        )

    cols = list(df.columns)

    if ref is None:
        ref = cols

    dates = pd.to_datetime(df["Date received"], errors="coerce")

    per_file.append({
        "file": os.path.basename(f),
        "rows": len(df),
        "three_product_rows": int(df["Product"].isin(PRODUCTS).sum()),
        "headers_match": cols == ref,
        "first_date": str(dates.min().date()) if dates.notna().any() else None,
        "last_date": str(dates.max().date()) if dates.notna().any() else None
    })

    frames.append(df[COLS].copy())

m = pd.concat(frames, ignore_index=True)

assert len(m) == sum(p["rows"] for p in per_file), (
    "Combined row count does not match the sum of file row counts."
)

assert not m["Complaint ID"].duplicated().any(), (
    "Duplicate Complaint IDs found. Investigate before continuing."
)


# --------------------------------------------------
# 2. Create the selected complaint population
# --------------------------------------------------

n_all = len(m)

s = m[m["Product"].isin(PRODUCTS)].copy()

bur = s["Company"].str.contains(
    BUREAUS,
    case=False,
    na=False
)

x = s[~bur].copy()

c = x[x[R].isin(CLOSED)].copy()


# --------------------------------------------------
# 3. Helper functions
# --------------------------------------------------

def pct(a, b):
    """Return a percentage rounded to one decimal place."""
    return round(100 * a / b, 1) if b else 0.0


def share(d, value):
    """Percentage of records with the specified company response."""
    return pct((d[R] == value).sum(), len(d))


# --------------------------------------------------
# 4. Metadata
# --------------------------------------------------

out = {
    "meta": {
        "source": (
            "CFPB Consumer Complaint Database, "
            "narratives archive (seven monthly exports)"
        ),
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
        "firm": (
            "typical mid-sized payments firm "
            "(unnamed, labelled typical)"
        )
    }
}


# --------------------------------------------------
# 5. Whole-file figures
# --------------------------------------------------

whole_closed = m[m[R].isin(CLOSED)]

out["whole_file"] = {
    "credit_reporting_share_pct": pct(
        (
            m["Product"]
            == "Credit reporting or other personal consumer reports"
        ).sum(),
        n_all
    ),
    "monetary_relief_pct_of_closed": share(
        whole_closed,
        "Closed with monetary relief"
    ),
    "any_relief_pct_of_closed": pct(
        whole_closed[R].isin(CLOSED[1:]).sum(),
        len(whole_closed)
    )
}


# --------------------------------------------------
# 6. Main findings
# --------------------------------------------------

out["headline"] = {
    "explanation_only_pct": share(c, CLOSED[0]),
    "monetary_relief_pct": share(c, CLOSED[1]),
    "non_monetary_relief_pct": share(c, CLOSED[2]),
    "any_relief_pct": pct(
        c[R].isin(CLOSED[1:]).sum(),
        len(c)
    ),
    "timely_yes_pct_of_slice_rows": pct(
        (x["Timely response?"] == "Yes").sum(),
        len(x)
    ),
    "timely_no_rows": int(
        (x["Timely response?"] == "No").sum()
    )
}


# --------------------------------------------------
# 7. Grouping function
# --------------------------------------------------

def group(d, key):
    rows = []

    for k, g in d.groupby(key):
        if len(g) < MIN_GROUP:
            continue

        rows.append({
            "group": str(k),
            "closed": len(g),
            "explanation_only_pct": share(g, CLOSED[0]),
            "any_relief_pct": pct(
                g[R].isin(CLOSED[1:]).sum(),
                len(g)
            )
        })

    return rows


# --------------------------------------------------
# 8. Results by product
# --------------------------------------------------

out["by_product"] = group(c, "Product")


# --------------------------------------------------
# 9. Results by month and in-progress complaints
# --------------------------------------------------

c["month"] = (
    pd.to_datetime(c["Date received"])
    .dt.to_period("M")
    .astype(str)
)

x["month"] = (
    pd.to_datetime(x["Date received"])
    .dt.to_period("M")
    .astype(str)
)

by_month = group(c, "month")

for row in by_month:
    row["in_progress"] = int(
        (
            (x["month"] == row["group"])
            & (x[R] == "In progress")
        ).sum()
    )

out["by_month"] = by_month


# --------------------------------------------------
# 10. Tag comparison
# --------------------------------------------------
# These categories distinguish complaints with:
# - Older American only
# - Servicemember only
# - Both tags
# - No tag
#
# Complaints with other tag combinations are not included
# in these four groups. Their count is reported separately.

t = c["Tags"].fillna("None").astype(str).str.strip()

older = t.str.contains(
    "Older American",
    case=False,
    na=False
)

service = t.str.contains(
    "Servicemember",
    case=False,
    na=False
)

no_tag = t.str.lower().isin(["none", ""])

tag_groups = [
    ("Older American only", older & ~service),
    ("Servicemember only", service & ~older),
    ("Both tags", older & service),
    ("No tag", no_tag)
]

tags = []

for name, mask in tag_groups:
    d = c[mask]

    if len(d) >= MIN_GROUP:
        tags.append({
            "group": name,
            "closed": len(d),
            "explanation_only_pct": share(d, CLOSED[0])
        })

covered_by_groups = (
    (older & ~service)
    | (service & ~older)
    | (older & service)
    | no_tag
)

out["by_tag"] = tags

out["tag_diagnostics"] = {
    "closed_rows": len(c),
    "older_american_tag_rows": int(older.sum()),
    "servicemember_tag_rows": int(service.sum()),
    "both_tags_rows": int((older & service).sum()),
    "no_tag_rows": int(no_tag.sum()),
    "rows_in_four_groups": int(covered_by_groups.sum()),
    "rows_with_other_tag_combinations": int((~covered_by_groups).sum()),
    "note": (
        "Tag groups are based on the Tags text field. "
        "Check actual source values and category definitions "
        "before interpreting group comparisons."
    )
}


# --------------------------------------------------
# 11. Company-level spread
# --------------------------------------------------

g = c.groupby("Company").agg(
    n=("Company", "size"),
    e=(
        R,
        lambda v: (v == CLOSED[0]).mean() * 100
    )
)

big = g[g.n >= 100]

bins = [
    (0, 60),
    (60, 80),
    (80, 90),
    (90, 100.01)
]

out["company_spread"] = {
    "companies_with_closed": len(g),
    "hidden_fewer_than_3": int((g.n < MIN_GROUP).sum()),
    "companies_100_plus": len(big),
    "min_pct": round(big.e.min(), 1) if len(big) else None,
    "median_pct": round(big.e.median(), 1) if len(big) else None,
    "max_pct": round(big.e.max(), 1) if len(big) else None,
    "buckets": [
        {
            "range": f"{lo}-{min(hi, 100)}%",
            "companies": int(
                ((big.e >= lo) & (big.e < hi)).sum()
            )
        }
        for lo, hi in bins
    ],
    "note": (
        "Companies are not named: the firm in this project is typical."
    )
}


# --------------------------------------------------
# 12. Write the output
# --------------------------------------------------

with open("summary.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

print(
    "Wrote summary.json;",
    len(c),
    "closed rows;",
    out["headline"]
)

print("Tag diagnostics:", out["tag_diagnostics"])
