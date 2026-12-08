import csv, collections, os
here = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(here, n), encoding="utf-8-sig")))
mine = {r["item"]: r["your_label (A/N/R/F)"].strip().upper() for r in read("rating_sheet.csv")}
key = {r["item"]: r["first_rater_label"] for r in read("key_do_not_open_before_rating.csv")}
bad = [i for i in key if mine.get(i) not in ("A", "N", "R", "F")]
if bad:
    raise SystemExit(f"{len(bad)} items not labelled yet: {', '.join(bad[:10])}")
def report(name, f):
    a = [f(mine[i]) for i in key]; b = [f(key[i]) for i in key]; n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in ca) / n ** 2
    print(f"{name}: agreement {po:.1%} ({round(po*n)}/{n}), Cohen's kappa {(po-pe)/(1-pe):.2f}")
report("Four labels", lambda x: x)
report("Actionable vs not", lambda x: x == "A")
print("Disagreements:", [(i, mine[i], key[i]) for i in key if mine[i] != key[i]])
