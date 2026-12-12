"""
Independent recomputation of the headline figures, using Python's csv module
only (no pandas) and separate logic from analysis.py.
Run:  python check_independent.py [folder with the seven CSVs, default ./data]
Compare the printed numbers with summary.json (headline and meta).
"""
import csv, glob, os, sys
csv.field_size_limit(10**9)
folder = sys.argv[1] if len(sys.argv) > 1 else "data"
PRODUCTS = {"Money transfer, virtual currency, or money service",
            "Checking or savings account", "Credit card"}
CLOSED = {"Closed with explanation", "Closed with monetary relief",
          "Closed with non-monetary relief"}
BUREAU_WORDS = ("experian", "equifax", "transunion")
rows = three = bureau = slice_rows = closed = expl = money = nonmoney = timely_yes = 0
for f in sorted(glob.glob(os.path.join(folder, "CCDB_Export_*.csv"))):
    with open(f, newline="", encoding="utf-8") as fh:
        rd = csv.reader(fh)
        h = next(rd)
        ip, ic, ir, it = (h.index(n) for n in
            ("Product", "Company", "Company response to consumer", "Timely response?"))
        for r in rd:
            rows += 1
            if r[ip] not in PRODUCTS:
                continue
            three += 1
            if any(w in r[ic].lower() for w in BUREAU_WORDS):
                bureau += 1
                continue
            slice_rows += 1
            if r[it] == "Yes":
                timely_yes += 1
            if r[ir] in CLOSED:
                closed += 1
                expl += r[ir] == "Closed with explanation"
                money += r[ir] == "Closed with monetary relief"
                nonmoney += r[ir] == "Closed with non-monetary relief"
p = lambda a, b: round(100 * a / b, 1)
print("rows in all files:", rows)
print("three-product rows:", three, "| bureau rows removed:", bureau, "| rows after:", slice_rows)
print("closed rows:", closed)
print("explanation only %:", p(expl, closed), "| monetary %:", p(money, closed),
      "| non-monetary %:", p(nonmoney, closed), "| any relief %:", p(money + nonmoney, closed))
print("timely yes % of slice rows:", p(timely_yes, slice_rows))
