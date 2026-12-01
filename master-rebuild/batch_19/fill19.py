"""19個目のまとまり（新規55品種）の表で、花期・草丈・USDA ゾーンを文献の値で埋める。

2026-12-01 ユーザーの決定:「耐寒性いがいは、文献の値でうめて。耐寒性はハーディネスゾーンだけ入れて欲しい」
- 花期 開始月・終了月 ← 「花期（文献）」の月（「盛夏」など月でないものは入れない）
- 草丈 最小・最大 ← 「草丈（文献）」の数
- 「花期（文献）」「草丈（文献）」が空の品種は、2026-12-01 に読んだ Gaißmayer・Jelitto のページの値を足す（下の ADD。出どころを同じ書き方で残す）
- 耐寒性（強・中の強 などの区分）は入れない。USDA 下限・上限が空の品種だけ、Jelitto（幅）→ stauden.de・Gaißmayer（下限だけ）の順で入れる（下の ZONE）
- どの列を足したかは「花期の食い違い」「草丈の食い違い」「耐寒性の食い違い」に書く
使い方（master-rebuild で）: python -I -X utf8 batch_19/fill19.py <combine19.py の出力.xlsx> <出力.xlsx>
"""
import re
import sys

import openpyxl

SRC, OUT = sys.argv[1], sys.argv[2]
NOTE = "文献の値を入れた（今のマスターに値がない。2026-12-01 ユーザーの決定）"
# 商品番号: (花期（文献）に足す文, 草丈（文献）に足す文)。もとの列が空のときだけ使う
ADD = {
    1638: (None, "15（Gaißmayer・種）"),
    1472: (None, "50〜70（Gaißmayer・種）"),
    373: (None, "20〜40（Gaißmayer・種）"),
    69: (None, "80〜100（Gaißmayer・種）"),
    9011: (None, "80〜100（Gaißmayer・種）"),
    9010: ("5〜6月（Jelitto・品種。ドイツの種子会社）", "25（Jelitto・品種。花を含む高さ）"),
    1839: ("5〜8月（Jelitto・品種。ドイツの種子会社）", "60（Jelitto・品種。花を含む高さ）"),
    9012: (None, "70（Jelitto・品種。花を含む高さ）"),
    9013: (None, "70（Jelitto・品種。花を含む高さ）"),
}
# 商品番号: (下限, 上限, 出どころ)。USDA 下限が空のときだけ使う
ZONE = {
    9009: (3, 9, "Jelitto・品種（Z3 - Z9。stauden.de・品種は Z4）"),
    9010: (4, 8, "Jelitto・品種（Z4 - Z8）"),
    9012: (5, 9, "Jelitto・品種（Z5 - Z9）"),
    9013: (5, 9, "Jelitto・品種（Z5 - Z9）"),
    1839: (5, 9, "Jelitto・品種（Z5 - Z9）"),
    9014: (5, 9, "Jelitto・品種（Z5 - Z9）"),
    9015: (3, 7, "Jelitto・品種（Z3 - Z7）"),
    1894: (4, 8, "Jelitto・品種（Z4 - Z8。Gaißmayer・品種は Z5）"),
    1364: (5, None, "stauden.de・品種（Winterhärtezone Z5。下限だけ）"),
    9022: (7, None, "stauden.de・品種（Winterhärtezone Z7。下限だけ）"),
    9024: (6, None, "stauden.de・品種（Winterhärtezone Z6。下限だけ）"),
}

wb = openpyxl.load_workbook(SRC)
ws = wb[wb.sheetnames[0]]
head = {c.value: c.column for c in ws[2] if c.value}
col = lambda name: head[name]
n = {"花期": 0, "草丈": 0, "USDA": 0, "足した花期": 0, "足した草丈": 0}
left = {"花期": [], "草丈": [], "USDA": []}
for row in range(3, ws.max_row + 1):
    no = ws.cell(row, col("商品番号")).value
    if no is None:
        continue
    get = lambda name: ws.cell(row, col(name)).value
    put = lambda name, v: setattr(ws.cell(row, col(name)), "value", v)
    add = ADD.get(no, (None, None))
    # 花期
    src = get("花期（文献）")
    if not src and add[0]:
        src = add[0]
        put("花期（文献）", src)
        n["足した花期"] += 1
    if get("花期 開始月") in (None, ""):
        s = str(src or "")
        nums = [int(x) for x in re.findall(r"\d+", re.sub(r"（.*$", "", s))]
        if nums and "月" in s and all(1 <= x <= 12 for x in nums):
            put("花期 開始月", nums[0])
            put("花期 終了月", nums[-1])
            put("花期の食い違い", NOTE)
            n["花期"] += 1
        else:
            left["花期"].append(no)
    # 草丈
    src = get("草丈（文献）")
    if not src and add[1]:
        src = add[1]
        put("草丈（文献）", src)
        n["足した草丈"] += 1
    if get("草丈 最小(cm)") in (None, ""):
        nums = [int(x) for x in re.findall(r"\d+", re.sub(r"（.*$", "", str(src or "")))]
        if nums:
            put("草丈 最小(cm)", nums[0])
            put("草丈 最大(cm)", nums[-1])
            put("草丈の食い違い", NOTE)
            n["草丈"] += 1
        else:
            left["草丈"].append(no)
    # USDA ゾーン（耐寒性の区分は入れない）
    if get("USDA 下限") in (None, ""):
        z = ZONE.get(no)
        if z:
            put("USDA 下限", z[0])
            if z[1] is not None:
                put("USDA 上限", z[1])
            put("耐寒性の食い違い", "USDA ゾーンの出どころ：" + z[2])
            n["USDA"] += 1
        else:
            left["USDA"].append(no)
wb.save(OUT)
print("入れた数", n)
print("空欄のまま", left)
