"""19個目のまとまり（今のマスターにない55品種）だけを、新マスターと同じ列の並びの表にする。

scripts/pilot/combine.py をそのまま使う（決め方は同じ）。違うのは2つだけ:
- 下書きは batch_19 のもの1つだけを読む（KEYS を差し替える）
- 「元のマスター」の代わりに、55品種の商品番号・植物名・学名だけを入れた仮の表を作って渡す
  （花時期・高さ・広がり・日照・耐寒性は空。combine.py は、マスターが空欄なら文献の値を使う）
使い方（master-rebuild で）:
  python -X utf8 batch_19/combine19.py <batch_19 の下書き.json があるフォルダ> <試作マスター.xlsx> <元のマスター.xlsx（見出しを借りるだけ）> <出力.xlsx>
"""
import glob
import json
import os
import sys

import openpyxl

CW, TRIAL, MASTER0, OUT = sys.argv[1:5]
H0 = [c.value for c in next(openpyxl.load_workbook(MASTER0, read_only=True)["Sheet1"].iter_rows(min_row=1, max_row=1))]
tmp = os.path.join(CW, "_master19.xlsx")
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Sheet1"
ws.append(H0)
for f in sorted(glob.glob("batch_19/input/*.json")):
    it = json.load(open(f, encoding="utf-8"))
    row = dict.fromkeys(H0)
    row.update({"商品番号": it["商品番号"], "植物名": it["植物名"], "学名": it["学名"]})
    for k in ("花時期", "高さ(cm)", "広がり(cm)", "日照条件", "耐寒性", "花色", "葉色主分類", "別名"):
        if k in row and it.get(k):
            row[k] = it[k]
    ws.append([row[h] for h in H0])
wb.save(tmp)

src = open("scripts/pilot/combine.py", encoding="utf-8").read()
old = 'KEYS = ["試行_3属*.json", "下書き_アスター*.json"] + re.findall(r\'\\d+: "(下書き_[^"]+)"\', src)'
assert old in src, "combine.py の KEYS の行が変わっている"
src = src.replace(old, 'KEYS = ["下書き_新規55品種*.json"]')
sys.argv = ["combine.py", CW, tmp, TRIAL, OUT]
exec(compile(src, "scripts/pilot/combine.py", "exec"), {"__name__": "__main__"})
