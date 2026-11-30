import csv, sys, collections
SRC, OUT, URL = sys.argv[1], sys.argv[2], sys.argv[3]
PICK = set(sys.argv[4].split(",")) if len(sys.argv) > 4 else None
rows = list(csv.reader(open(SRC, encoding="cp932", newline="")))
h, rows = rows[0], rows[1:]
IMG = [i for i, x in enumerate(h) if "画像" in x and "URL" in x]
i7 = [i for i in IMG if "７" in h[i] or "7" in h[i]][0]
iK = h.index("型番"); iID = h.index("商品ID")
print(len(h), [h[i] for i in IMG], "i7", i7, h[i7])
ext = collections.Counter((r[i7].rsplit(".", 1)[-1].split("?")[0] if r[i7] else "空") for r in rows)
print("rows", len(rows), ext)
out = []
for r in rows:
    if PICK is not None and r[iK] not in PICK:
        continue
    if not r[i7].split("?")[0].endswith(".png"):
        continue
    rr = list(r)
    for i in IMG:
        rr[i] = ""
    rr[i7] = URL
    out.append(rr)
    if PICK:
        print(r[iID], r[iK], r[i7])
with open(OUT, "w", encoding="cp932", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_ALL, lineterminator=chr(13) + chr(10)).writerows(out)
print("out", len(out))
