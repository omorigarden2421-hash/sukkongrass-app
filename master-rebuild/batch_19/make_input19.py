"""19個目のまとまり: 2027カタログに新しく載せる55品種（今のマスターにない品種）の入力を作る。

2026-12-01。在庫表（ハウス棚卸し 2026-11-26）で 2026カタログ非掲載・手書きの ○ か ck が付いた品種。
今のマスターに行がないので、花時期・高さ・耐寒性・花色・広がり・葉色は空（文献の値を使う）。
学名はこちらで当てた（「要確認」は、売っているものがその学名でよいかユーザーに確かめる）。
商品番号のない品種は仮番号 9001〜（在庫表の並び順）。
使い方: python -X utf8 batch_19/make_input19.py batch_19/input
"""
import json
import os
import re
import sys

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
# (商品番号 or None, 在庫表の植物名, 学名, 要確認メモ)
L = [
 (None, "アイリス サンギネア 白花", "Iris sanguinea 'Alba'", "在庫表は「アイリス(品種不明)」。2026-12-01 に「アイリス サンギネア 白花」と決定。品種名 'Alba' は仮（白花の系統名が分かれば直す）"),
 (None, "アキレジア ローズバロー", "Aquilegia vulgaris var. stellata 'Rose Barlow'", ""),
 (None, "アークトスタフィロス 'バンクーバージェイド'", "Arctostaphylos uva-ursi 'Vancouver Jade'", ""),
 (None, "アークトスタフィロス マサチューセッツ", "Arctostaphylos uva-ursi 'Massachusetts'", ""),
 (318, "アシリウム ワイルドウッドツイスト", "Athyrium 'Wildwood Twist'", ""),
 (None, "アジュガ レプタンス ピンクライトニング", "Ajuga reptans 'Pink Lightning'", ""),
 (1638, "アジュガ レプタンス ライムグロー", "Ajuga reptans 'Lime Glow'", "要確認：品種名のつづり（'Lime Glow'／'Limeglow'）"),
 (516, "アスクレピアス トゥベローサ", "Asclepias tuberosa", ""),
 (None, "アスター キダチコンギク", "Symphyotrichum pilosum", "要確認：キダチコンギク＝Symphyotrichum pilosum（Aster pilosus）として当てた"),
 (1472, "アストランティア イエローマーブル", "Astrantia major 'Yellow Marble'", "要確認：品種名（文献に見つからないかもしれない）"),
 (1140, "アストランティア クラレット", "Astrantia major 'Claret'", ""),
 (972, "アストランティア スターオブビューティ", "Astrantia major 'Star of Beauty'", ""),
 (None, "アデノフォラ リリフォーリア", "Adenophora liliifolia", ""),
 (373, "アネモネ シルベストリス マドンナ", "Anemone sylvestris 'Madonna'", "要確認：今のマスターの アネモネ 'マドンナ' と同じ品種か（商品番号が別）"),
 (1594, "アネモネ ダイアナ(シュウメイギク)", "Anemone hupehensis 'Diana'", "要確認：種（hupehensis／× hybrida）"),
 (26, "アメリカツルマサキ エメラルドゴールド", "Euonymus fortunei 'Emerald 'n' Gold'", ""),
 (None, "アリウム ミレニアム", "Allium 'Millenium'", ""),
 (40, "エキナセア テネシエンシス", "Echinacea tennesseensis", ""),
 (449, "エノテラ スプリングゴールド", "Oenothera fruticosa 'Spring Gold'", ""),
 (820, "エリカ カルネア スノークィーン", "Erica carnea 'Snow Queen'", ""),
 (None, "エリゲロン スペシオーサス グランディフローラス", "Erigeron speciosus 'Grandiflorus'", ""),
 (541, "カルーナ マルリエス", "Calluna vulgaris 'Marlies'", ""),
 (818, "カルーナ レッドフェイバリット", "Calluna vulgaris 'Red Favorit'", ""),
 (1893, "カレックス ブロンズフォーム", "Carex comans 'Bronze Form'", "要確認：種（comans の銅葉として当てた）"),
 (None, "カレックス ロゼア", "Carex rosea", ""),
 (68, "カンパニュラ ダブルブルー", "Campanula persicifolia 'Double Blue'", "要確認：種（モモバギキョウ persicifolia の八重として当てた）"),
 (69, "カンパニュラ ダブルホワイト", "Campanula persicifolia 'Double White'", "要確認：種（モモバギキョウ persicifolia の八重として当てた）"),
 (None, "カンパニュラ トラケリウム フローレプレノ", "Campanula trachelium 'Flore Pleno'", ""),
 (1364, "カンパニュラ プラムワイン", "Campanula 'Plum Wine'", ""),
 (None, "カンパニュラ ミーディアム フローレプレナ ピンクダブル", "Campanula medium 'Flore Pleno Pink'", "品種名は仮（八重咲きのピンク。2年草）"),
 (None, "カンパニュラ ミーディアム フローレプレナ ブルーダブル", "Campanula medium 'Flore Pleno Blue'", "品種名は仮（八重咲きの青。2年草）"),
 (1839, "クレマチス モンゴリアンスノーフレーク", "Clematis hexapetala 'Mongolian Snowflakes'", ""),
 (538, "ゲーラーディア マキシマオーレア", "Gaillardia aristata 'Maxima Aurea'", ""),
 (134, "ゲラニウム ファエウム モーニングウィドウ(黒花)", "Geranium phaeum 'Mourning Widow'", "要確認：品種名か、種そのもの（英名 Mourning Widow）か"),
 (None, "ゲンチアナ トリフローラ ジャポニカ", "Gentiana triflora var. japonica", ""),
 (None, "コドノプシス クレマティディア", "Codonopsis clematidea", ""),
 (None, "シレネ アルペストリス スタードリームス", "Silene alpestris 'Starry Dreams'", ""),
 (None, "スピレア キャンドルライト", "Spiraea japonica 'Candlelight'", ""),
 (1894, "セスレリア ニチダ", "Sesleria nitida", ""),
 (1251, "ディクタムナス プルプレウス", "Dictamnus albus var. purpureus", ""),
 (None, "ハコネクロア マクラ アルボストリアータ", "Hakonechloa macra 'Albostriata'", ""),
 (None, "ヒューケラ アメリカーナ メルティングファイヤー", "Heuchera americana 'Melting Fire'", ""),
 (None, "ヒューケラ コーラルプチ", "Heuchera sanguinea 'Coral Petite'", ""),
 (1407, "ヒューケラ シヌック", "Heuchera 'Chinook'", ""),
 (1742, "ヒューケラ スザンヌ", "Heuchera 'Susanna'", "要確認：品種名のつづり（'Susanna'／'Suzanne'）"),
 (1744, "ヒューケラ チェリージュビリー", "Heuchera 'Cherries Jubilee'", ""),
 (1738, "ヒューケラ ベスビウス", "Heuchera 'Vesuvius'", ""),
 (782, "フィリペンデュラ ブルガリス フローレプレノ", "Filipendula vulgaris 'Multiplex'", "'Flore Pleno'・'Plena' は 'Multiplex' の別名として当てた"),
 (208, "フェスツーカ ゴールデントゥペ", "Festuca glauca 'Golden Toupee'", ""),
 (None, "フォプシス スティローサ", "Phuopsis stylosa", ""),
 (1320, "ヘリアンサス サリシフォリウス(ヤナギバヒマワリ)", "Helianthus salicifolius", ""),
 (None, "ヘレニウム ティップトップ", "Helenium 'Tip Top'", ""),
 (None, "ホスタ ピルグリム", "Hosta 'Pilgrim'", ""),
 (None, "ポテンチラ エミリ", "Potentilla 'Emilie'", ""),
 (None, "八重咲きシュウメイギク(白)", "Anemone × hybrida 'Whirlwind'", "要確認：品種（白の八重＝'Whirlwind' として仮に当てた。違えば品種名なしに戻す）"),
]
tmp = 9000
items = []
for n, (no, name, sci, memo) in enumerate(L, 1):
    if no is None:
        tmp += 1
        no = tmp
    g = sci.split()[0]
    cv = re.search(r"'(.+)'", sci)
    head = re.sub(r"'.*$", "", sci).replace("×", " x ").split()
    words = [w for w in head[1:] if w != "x"]
    hybrid = "x" in head[1:] or not words
    species = f"{g} {words[0]}" if words and re.fullmatch(r"[a-z\-]+", words[0]) else f"{g} hybrid"
    if sci.startswith("Anemone × hybrida"):
        species = "Anemone hybrida"
    it = {"商品番号": no, "植物名": name, "学名": sci, "属": g, "species": species, "交配種": hybrid,
          "品種名": cv.group(1) if cv else None, "在庫あり": True,
          "花時期": None, "高さ(cm)": None, "耐寒性": None, "花色": None, "広がり(cm)": None, "葉色主分類": None,
          "仮番号": no > 9000, "学名メモ": memo, "id": f"Nw{n:02d}"}
    items.append(it)
    json.dump(it, open(f"{out}/{it['id']}.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
sp = sorted({it["species"] for it in items})
print(len(items), "種のまとまり", len(sp))
for s in sp:
    print(" ", s, [it["id"] for it in items if it["species"] == s])
