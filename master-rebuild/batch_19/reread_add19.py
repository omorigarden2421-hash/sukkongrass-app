"""out/<項目>_b19.json を確かめ、--merge が付いていればリポジトリ直下の <項目>_reread.json に55品種ぶんを足す。
確かめること: 55件・キーが55品種の商品番号・値のキーの形が既存と同じ・決め手の引用が書き出しにある"""
import json, sys, io, re, glob, collections
D = sys.argv[1]; items = sys.argv[2].split(","); MERGE = "--merge" in sys.argv
ids = {str(json.load(open(f, encoding="utf-8"))["商品番号"]) for f in glob.glob("batch_19/input/*.json")}
norm = lambda t: re.sub(r"[\s　]+", " ", str(t)).strip().lower()
for it in items:
    f = f"{it}_reread.json"
    raw = io.open(f, encoding="utf-8", newline="").read()
    a = json.loads(raw)
    b = json.load(open(f"{D}/out/{it}_b19.json", encoding="utf-8"))
    dump = {str(json.loads(l)["商品番号"]): norm(l) for l in open(f"{D}/{it}_dump.jsonl", encoding="utf-8")}
    keysets = collections.Counter(tuple(v.keys()) for v in a.values())
    allkeys = set(k for ks in keysets for k in ks)
    prob = []
    if set(b) != ids: prob.append(f"キーが違う: 足りない {sorted(ids - set(b))[:5]} 余分 {sorted(set(b) - ids)[:5]}")
    if set(b) & set(a): prob.append(f"既存と重なる {sorted(set(b) & set(a))[:5]}")
    newsets = collections.Counter(tuple(v.keys()) for v in b.values())
    for ks, n in newsets.items():
        if ks not in keysets:
            extra = [k for k in ks if k not in allkeys]
            prob.append(f"既存にないキーの並び（{n}件） 既存にないキー: {extra} 並び: {ks}")
    # 引用が書き出しにあるか
    nq = bad = 0
    badex = []
    for k, v in b.items():
        for key, val in v.items():
            if "決め手" not in key or not val: continue
            for seg in re.split(r"\s*[／/]\s*(?=\[)|(?<=[^\[])\s*／\s*(?=[^\]]*\[)", str(val)):
                m = re.match(r"\s*(?:[^\[\]:：]{0,12}[:：])?\s*\[[^\]]+\]\s*(.+)", seg, flags=re.S)
                if not m: continue
                q = norm(m.group(1)).strip(" 。.…")
                q = re.sub(r"（[^（）]*）$", "", q).strip()
                parts = [p.strip(" .") for p in re.split(r"\s*(?:…|\.\.\.)\s*", q) if len(p.strip()) >= 6]
                nq += 1
                if not all(p in dump.get(k, "") for p in parts):
                    bad += 1
                    if len(badex) < 8: badex.append((k, key, seg[:110]))
    vals = {key: collections.Counter(json.dumps(v.get(key), ensure_ascii=False) for v in b.values()).most_common(8)
            for key in list(next(iter(b.values())).keys())[:4] if "決め手" not in key and key not in ("メモ", "商品番号")}
    print(f"== {it}: {len(b)}件 問題 {len(prob)} 引用 {nq} 書き出しにない引用 {bad}")
    for p in prob: print("   !", p)
    for e in badex: print("   ? 引用", e)
    for key, c in vals.items(): print("  ", key, c)
    if MERGE and not prob:
        for ind in (0, 1, 2, None):
            if json.dumps(a, ensure_ascii=False, indent=ind) == raw.replace(chr(13), "").rstrip(chr(10)): break
        else:
            print("   ! 既存の書き方が再現できないので足さない"); continue
        a.update(b)
        out = json.dumps(a, ensure_ascii=False, indent=ind)
        if raw.endswith(chr(10)): out += chr(10)
        if chr(13) + chr(10) in raw: out = out.replace(chr(10), chr(13) + chr(10))
        io.open(f, "w", encoding="utf-8", newline="").write(out)
        print(f"   足した → {len(a)}件")
