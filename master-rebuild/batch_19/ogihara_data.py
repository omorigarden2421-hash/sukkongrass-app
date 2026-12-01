# おぎはら植物園「おぎはら植物図鑑」（s20）: 19個目のまとまり（2027カタログに新しく載せる55品種。batch_19/input）。
# 2026-12-01 に読んだ（curl。scripts/tools/ogi_search.py と ogi_page2.py）。図鑑を、学名17個と日本語の呼び名60語ほど
#   （アヤメ・アイリス・アジュガ・シダ・アストランティア・アネモネ・秋明菊・アリウム・エキナセア・エリカ・エリゲロン・カルーナ・カレックス・
#   カンパニュラ・桃葉・クレマチス・ガイラルディア・フウロソウ・リンドウ・ゲンチアナ・コドノプシス・シレネ・シモツケ・セスレリア・ディクタムナス・
#   フウチソウ・ツボサンゴ・ヒューケラ・フィリペンデュラ・フェスツカ・フォプシス・ヘレニウム・ギボウシ・ポテンティラ ほか）で検索。
#   品種のページ（または売っている種そのもののページ）が一致したのは 12品種、同じ種のページだけ当てたのは 9品種。
# 図鑑の書き方が入力と違うもの:
#   ローズバローは Aquilegia vulgaris plena 'Rose Barlow'、ヘレニウム 'Tip Top' は Helenium bigelovii 'Tip Top'、
#   黒花フウロは Geranium phaeum var. phaeum（品種名なし。入力の 'Mourning Widow' は英名なので、売っている商品そのもののページとして当てた）、
#   八重咲きロクベンシモツケは Filipendula vulgaris 'Plena'（入力は 'Multiplex'。同じ品種の別名として当てた）、
#   フェスツカ 'ゴールデンタッピー' は Festuca glauca 'Golden Toupee'。
# 同じ種のページだけ当てたもの（level は species）:
#   アジュガ2品種（756 アジュガ レプタンス）、アストランティア 'Yellow Marble'・'Claret'（814 マヨール。実生苗のページ）、
#   アネモネ シルベストリス 'Madonna'（244。試作 P23 と同じ扱い＝種のページ）、カンパニュラ パーシフォリアの八重2品種（76 桃葉キキョウ。入力の種は要確認）、
#   カレックス ブロンズフォーム（1594 'Bronze Curls'。同じ Carex comans の銅葉だが名前が違うので種の扱い。要確認）、
#   ハコネクロア 'Albostriata'（1580 斑入りフウチ草。図鑑は品種名なし・黄緑色の斑と書くので、種の扱い）、ヒューケラ サンギネア 'Coral Petite'（1171 赤花ツボサンゴ）。
# 図鑑になかったもの: アイリス サンギネア、アークトスタフィロス、アシリウム 'Wildwood Twist'、キダチコンギク、アデノフォラ リリフォリア、
#   シュウメイギク（'Diana'・白の八重。図鑑のシュウメイギクはスワンの系統など6品種だけ）、ツルマサキ 'Emerald 'n' Gold'、エキナセア テネシエンシス、
#   エノテラ 'Spring Gold'、エリカ カルネア、エリゲロン スペシオサス、カルーナ、カレックス ロゼア、カンパニュラ トラケリウム・'Plum Wine'・メディウム、
#   クレマチス ヘキサペタラ、ガイラルディア 'Maxima Aurea'、エゾリンドウ、コドノプシス クレマティデア、シレネ アルペストリス、スピレア 'Candlelight'、
#   セスレリア ニチダ、ヒューケラ 'Melting Fire'・'Chinook'・'Susanna'・'Vesuvius'、ヤナギバヒマワリ、ポテンティラ 'Emilie'。
URL = "https://www.ogis.co.jp/gallery/page01.php?id="
CHECKED = "2026-12-01"
S2 = "日向～やや半日陰"
HS = "やや半日陰"
OGIHARA = [
 (["Nw02"], 433, "オダマキ ‘ローズバロー’ Aquilegia vulgaris plena 'Rose Barlow'", "cultivar", "中", HS,
  [("habit", "クリアピンクの八重咲き 大株に育つと、たくさんの花を立ち上げ見事")]),
 (["Nw08"], 2669, "アスクレピアス チューベロサ Asclepias tuberosa", "cultivar", "強", "日向",
  [("evergreen", "常緑～半常緑"), ("habit", "アスクレピアスの中でも丈夫で宿根性の種類"), ("cut_flower", "四季咲きで花期も長く、花壇、寄せ植え、切り花にも向く")]),
 (["Nw12"], 826, "アストランティア ‘スターオブビューティ’® Astrantia major 'Star of Beauty'", "cultivar", "中", HS,
  [("habit", "花はやや小さめながら花つきが良く、コンパクトに咲き揃う")]),
 (["Nw10", "Nw11"], 814, "アストランティア マヨール Astrantia major", "species", "中", HS,
  [("heat_humidity", "暖地では水はけ良い土で植え夏は強乾燥に注意する 寒冷地では花期も長く放任でも大株に育て易い")]),
 (["Nw14"], 244, "アネモネ シルベストリス Anemone sylvestris", "species", "中", S2,
  [("habit", "春は特に花つき良く、夏～秋も少しずつ花を上げ長く楽しめる")]),
 (["Nw17"], 2636, "アリウム ‘ミレニアム’ Allium 'Millenium'", "cultivar", "強", "日向",
  [("heat_humidity", "従来のアリウムと違い、真夏に咲き、耐暑性が強い品種"), ("habit", "植えっぱなしでよく育つ")]),
 (["Nw34"], 1043, "黒花フウロ (ファエウム) Geranium phaeum var. phaeum", "cultivar", "強", S2,
  [("heat_humidity", "性質が強健で耐暑性があり、大株に育て易い"), ("evergreen", "冬季常緑種")]),
 (["Nw40"], 1139, "ディクタムナス パープレウス Dictamnus albus var. purpureus", "cultivar", "強", "日向",
  [("fragrance", "全草にレモンのような爽やかな香りを持つ"), ("habit", "花茎が直立して美しい草姿で、ボーダーガーデンなどにもおすすめ")]),
 (["Nw41"], 1580, "斑入りフウチ草 Hakonechloa macra", "species", "強", HS,
  [("evergreen", "落葉性"), ("seasonal_foliage", "特に秋は赤みが強く紅葉し美しい")]),
 (["Nw46"], 1206, "ツボサンゴ ‘チェリーズジュビリー’ Heuchera ‘Cherries Jubilee’", "cultivar", "中", HS,
  [("habit", "鮮やかなチェリーレッドの花とブロンズ色の葉がコントラスト良く美しい")]),
 (["Nw49"], 1584, "フェスツカ ‘ゴールデンタッピー’ Festuca glauca 'Golden Toupee'", "cultivar", "強", "日向",
  [("evergreen", "常緑性"), ("habit", "生育がゆっくりな小型種でコンテナーや寄せ植えにも良い")]),
 (["Nw50"], 2377, "フォプシス スティローサ Phuopsis stylosa", "cultivar", "強", "日向",
  [("spread_mode", "広がるように ふえて、暑さ、寒さ、乾燥に耐える丈夫な多年草で、放任でよく育ちグランドカバーに最適"),
   ("heat_humidity", "暑さ、寒さ、乾燥に耐える丈夫な多年草"), ("pruning", "花後は短く切り戻し、姿を整える")]),
 (["Nw52"], 2538, "ヘレニウム ‘チップ トップ’ Helenium bigelovii 'Tip Top'", "cultivar", "強", "日向",
  [("evergreen", "半常緑～落葉"), ("cut_flower", "切り花にも人気で放任でも育つ丈夫な宿根草"), ("habit", "草丈が低く、倒伏しにくいうえ、花つきも良い優秀なヘレニウム")]),
 (["Nw53"], 1529, "ギボウシ(ホスタ) ‘ピルグリム’ Hosta ‘Pilgrim’", "cultivar", "強", "半日陰",
  [("habit", "厚手の葉が低く横に広がる強健種")]),
 (["Nw48"], 980, "八重咲きロクベンシモツケ Filipendula vulgaris ‘Plena’", "cultivar", "中", HS,
  [("habit", "葉は切れ込みが深く、シダ植物のようで特徴的")]),
 (["Nw24"], 1594, "カレックス ‘ブロンズカール’ Carex comans 'Bronze Curls'", "species", "強", "日向",
  [("habit", "茶褐色のグラスの中では小型で葉が細く寄せ植えなどに使い易い")]),
 (["Nw06", "Nw07"], 756, "アジュガ レプタンス Ajuga reptans", "species", "強", S2,
  [("spread_mode", "旺盛にほふく枝を出し地面を覆いグランドカバーに最適")]),
 (["Nw43"], 1171, "赤花ツボサンゴ Heuchera sanguinea", "species", "中", HS,
  [("habit", "半日陰で咲く鮮やかな花は少ないのでシェードガーデンに重宝します")]),
 (["Nw26", "Nw27"], 76, "桃葉キキョウ (カンパニュラ パーシフォリア) Campanula persicifolia", "species", "中", HS,
  [("habit", "株が大きくなるとたくさんの花を立ち上げ見事")]),
]
SIBLING = {}
