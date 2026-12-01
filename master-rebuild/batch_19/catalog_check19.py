"""新規55品種の表から、カタログに載せる項目だけを抜き出した確認用のエクセルを作る。

2026-12-01 ユーザー:「今回新たにデータを作った品種たちについて、もう一度確認をする。カタログに載せる項目のみで、エクセルにして。」
カタログ（catalog_full_15up.pdf）の1品種の項目: 植物名・学名・花時期・花色・高さ・日照・耐寒性・耐暑性・蒸れ耐性（ほかに価格・説明文・No.）。
価格と説明文は、この表のデータにないので入れない（価格はリポジトリで扱わない）。
使い方（master-rebuild で）: python -I -X utf8 batch_19/catalog_check19.py <fill19.py の出力.xlsx> <出力.xlsx>
"""
import glob
import json
import re
import sys

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

SRC, OUT = sys.argv[1], sys.argv[2]
memo = {}
for f in glob.glob("batch_19/input/*.json"):
    d = json.load(open(f, encoding="utf-8"))
    memo[d["商品番号"]] = (d.get("学名メモ") or "", bool(d.get("仮番号")))

ws0 = openpyxl.load_workbook(SRC, read_only=True)
ws0 = ws0[ws0.sheetnames[0]]
rows = list(ws0.iter_rows(values_only=True))
h = list(rows[1])
ix = {c: n for n, c in enumerate(h) if c}


def rng(a, b, unit=""):
    if a in (None, ""):
        return ""
    return f"{a}{unit}" if b in (None, "", a) else f"{a}〜{b}{unit}"


HEAD = ["商品番号", "植物名", "学名", "花時期", "花色", "高さ(cm)", "日照", "耐寒性（ゾーン）", "耐暑性", "蒸れ耐性", "確認してほしい点"]
WIDTH = [9, 34, 40, 11, 26, 10, 14, 12, 8, 8, 70]
out = []
for r in rows[2:]:
    g = lambda c: r[ix[c]]
    no = g("商品番号")
    if no is None:
        continue
    note = []
    m, kari = memo.get(no, ("", False))
    if kari:
        note.append("商品番号は仮の番号")
    if m:
        note.append("学名：" + m)
    # 花時期
    bloom = rng(g("花期 開始月"), g("花期 終了月"), "月")
    bsrc = str(g("花期（文献）") or "")
    if bloom:
        where = "ドイツ" if "ドイツ" in bsrc else ("米国セントルイス" if "セントルイス" in bsrc else "")
        lv = "種の値" if "・種" in bsrc else ""
        note.append("花時期は" + "・".join(x for x in (where and where + "での時期", lv) if x) if (where or lv) else "")
    elif "盛夏" in bsrc:
        note.append("花時期：文献は「盛夏」とだけ")
    else:
        note.append("花時期：文献に値なし")
    # 花色
    col = g("花色（分類）") or ""
    det = re.sub(r"（[^（）]*）$", "", str(g("花色（詳細）") or "")).strip()
    det = re.sub(r"（文）$", "", det).strip()
    color = col + (f"（{det}）" if col and det and len(det) <= 40 else "")
    if not col:
        note.append("花色：品種のページに値なし")
    # 高さ
    height = rng(g("草丈 最小(cm)"), g("草丈 最大(cm)"))
    hsrc = str(g("草丈（文献）") or "")
    if not height:
        note.append("高さ：文献に値なし")
    elif "RHS の幅" in hsrc:
        note.append("高さは RHS の大きさの区分（実際の幅ではない）")
    elif "・種" in hsrc:
        note.append("高さは種の値")
    # 日照
    sun = g("日照") or ""
    if not sun:
        note.append("日照：文献に値なし")
    # 耐寒性（区分は入れない。ゾーンだけ）
    zone = rng(g("USDA 下限"), g("USDA 上限"))
    if not zone:
        note.append("ゾーン：文献に値なし")
    # 耐暑性・蒸れ耐性
    heat = g("耐暑性") or ""
    humid = g("蒸れ耐性") or ""
    if heat and g("耐暑性の信頼度") == "低":
        note.append("耐暑性は確かさ 低")
    if not heat:
        note.append("耐暑性：文献に記述なし")
    if not humid:
        note.append("蒸れ耐性：文献に記述なし")
    bl = str(g("北海道ブルーリスト") or "")
    if bl and bl != "掲載なし":
        note.append("北海道ブルーリスト " + bl)
    out.append([no, g("植物名"), g("学名（正名）"), bloom, color, height, sun, zone, heat, humid, "／".join(x for x in note if x)])

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "新規55品種（カタログの項目）"
ws.append(HEAD)
for row in out:
    ws.append(row)
thin = Side(style="thin", color="BBBBBB")
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="4A6B2A")
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
for n, w in enumerate(WIDTH, 1):
    ws.column_dimensions[openpyxl.utils.get_column_letter(n)].width = w
blank = PatternFill("solid", fgColor="FFF2CC")
for row in ws.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(vertical="top", wrap_text=True)
        c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
        if c.column in (4, 5, 6, 7, 8, 9, 10) and c.value in (None, ""):
            c.fill = blank
ws.freeze_panes = "C2"
ws2 = wb.create_sheet("この表について")
for line in [
    "新しく載せる55品種（2027カタログ。今のマスター916品種にない品種）の、カタログに載せる項目だけの確認用の表です。",
    "項目：植物名・学名・花時期・花色・高さ・日照・耐寒性・耐暑性・蒸れ耐性（カタログの1品種ぶんと同じ）。価格と説明文は入れていません。",
    "値はすべて文献から取りました（推測では埋めていません）。黄色のセルは、文献に値がなくて空欄のところです。",
    "花時期：ドイツ（stauden.de・Jelitto）か米国セントルイス（MBG）での月です。広尾町の時期とはずれます。カタログは「初夏～盛夏」のような季節の語なので、載せるときに直す必要があります。",
    "高さ：文献の値（cm）。「RHS の大きさの区分」と書いてある品種は、10〜50、50〜100 のような区分で、実際の高さの幅ではありません。",
    "耐寒性：強・中の強 などの区分は入れていません（ユーザーの決定 2026-12-01）。ハーディネスゾーン（USDA）の下限〜上限だけです。",
    "耐暑性・蒸れ耐性：強／中／弱。これまでの916品種と同じ決め方（おぎはら植物園と欧米の文献）です。",
    "花色：分類（ピンク・白 など）。かっこの中は文献の語です。",
    "直したい値は、セルを書き直してください。「確認してほしい点」に、仮の学名や、種のページの値を使ったところを書いてあります。",
]:
    ws2.append([line])
ws2.column_dimensions["A"].width = 120
wb.save(OUT)
print("行", len(out), "空欄:", {HEAD[i]: sum(1 for r in out if not r[i]) for i in range(3, 10)})
