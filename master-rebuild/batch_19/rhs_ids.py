# RHS（s01）の植物ページの番号: 19個目のまとまり（在庫表から足した55品種。アイリス サンギネアから八重咲きシュウメイギクまで）。
# 探し方は scripts/pilot/rhs_ids.py と同じ（2026-12-01。アプリ内のブラウザーで検索ページ62件を順に開き、結果のリンクから名前と番号を拾った）。
#   候補70ページを scripts/tools/rhs_check.py で読み、Name Status と栽培の項目の有無を見て選んだ。
#   「名前だけの登録」は栽培の項目がないページ（項目数5〜6）。
# 試行ID: (番号, RHS の表記, メモ)
RHS = {
 "Nw01": (79270, "Iris sanguinea 'Alba'", "名前だけの登録。RHS で未確定（Unresolved）。品種名 'Alba' は仮。RHS には Iris sanguinea 'Snow Queen'（118605。Accepted、栽培の項目あり）のページもある"),
 "Nw02": (113448, "Aquilegia vulgaris var. stellata 'Rose Barlow' (Barlow Series) (d)", ""),
 "Nw03": (99909, "Arctostaphylos uva-ursi 'Vancouver Jade'", ""),
 "Nw04": (47410, "Arctostaphylos uva-ursi 'Massachusetts'", "名前だけの登録。Arctostaphylos 'Massachusetts Variety'（27012）は RHS でシノニム扱い"),
 "Nw05": (168823, "Athyrium niponicum var. pictum 'Wildwood Twist'", "名前だけの登録。RHS は Athyrium niponicum var. pictum の品種としている（マスターは Athyrium の交配種）"),
 "Nw06": (301679, "Ajuga 'Pink Lightning' (v)", "RHS は種を書かず Ajuga 'Pink Lightning'（マスターは Ajuga reptans）"),
 "Nw08": (43609, "Asclepias tuberosa", ""),
 "Nw09": (340708, "Symphyotrichum pilosum", "名前だけの登録。Aster pilosus（335566）は RHS でシノニム扱い"),
 "Nw11": (62713, "Astrantia major 'Claret'", ""),
 "Nw13": (49690, "Adenophora liliifolia", "名前だけの登録"),
 "Nw14": (359844, "Anemone sylvestris 'Madonna'", "名前だけの登録。RHS で未確定（Unresolved）"),
 "Nw16": (96928, "Euonymus fortunei 'Emerald 'n' Gold' (v)", ""),
 "Nw17": (315303, "Allium 'Millennium'", "RHS のつづりは 'Millennium'（マスターは 'Millenium'）。RHS で未確定（Unresolved）"),
 "Nw18": (31972, "Echinacea tennesseensis", ""),
 "Nw19": (66036, "Oenothera fruticosa subsp. glauca 'Frühlingsgold' (v)", "名前だけの登録。RHS で未確定（Unresolved）。RHS に 'Spring Gold' の名前はなく、ドイツ語名 'Frühlingsgold'（斑入り）のページを当てた。同じ品種か要確認"),
 "Nw20": (99707, "Erica carnea f. alba 'Snow Queen'", ""),
 "Nw21": (211808, "Erigeron speciosus 'Grandiflora'", "名前だけの登録。RHS で未確定（Unresolved）。RHS のつづりは 'Grandiflora'（マスターは 'Grandiflorus'）"),
 "Nw22": (108310, "Calluna vulgaris 'Marlies'", ""), "Nw23": (89759, "Calluna vulgaris 'Red Favorit' (d)", ""),
 "Nw24": (95867, "Carex comans bronze-leaved", "RHS に 'Bronze Form' の名前はなく、銅葉の系統のページ（bronze-leaved）を当てた"),
 "Nw25": (175458, "Carex rosea", "名前だけの登録"),
 "Nw26": (366825, "Campanula persicifolia 'Double Blue' (d)", "RHS で未確定（Unresolved）。品種名は仮。RHS には Campanula persicifolia double blue-flowered（94595。名前だけの登録）のページもある"),
 "Nw29": (278112, "Campanula punctata 'Plum Wine'", "名前だけの登録。RHS で未確定（Unresolved）。RHS は Campanula punctata の品種としている（マスターは Campanula の交配種）"),
 "Nw30": (206686, "Campanula medium 'Flore Pleno'", "名前だけの登録。八重咲きのページ。色別（ピンク）のページはない"),
 "Nw31": (206686, "Campanula medium 'Flore Pleno'", "名前だけの登録。八重咲きのページ。色別（青）のページはない"),
 "Nw32": (285376, "Clematis hexapetala 'Mongolian Snowflakes'", "名前だけの登録。RHS ではシノニム扱い（正名は要確認）"),
 "Nw33": (152412, "Gaillardia aristata Pursh 'Maxima Aurea' [1]", "RHS で未確定（Unresolved）。Gaillardia 'Maxima Aurea'（219995）はシノニム扱い"),
 "Nw34": (47885, "Geranium phaeum 'Mourning Widow'", "RHS ではシノニム扱い（同じページの別名に 'Lady in Black'・black-flowered がある。正名は要確認）"),
 "Nw35": (354429, "Gentiana triflora subsp. japonica", "名前だけの登録。RHS は亜種（subsp. japonica）としている（マスターは var. japonica）"),
 "Nw36": (4080, "Codonopsis clematidea", ""),
 "Nw37": (518074, "Heliosperma alpestre 'Starry Dreams'", "RHS の正名は Heliosperma alpestre（Silene alpestris 'Starry Dreams' 344300 はシノニム扱い）"),
 "Nw38": (142466, "Spiraea japonica 'Candlelight'", ""), "Nw39": (65501, "Sesleria nitida", ""),
 "Nw40": (99768, "Dictamnus albus var. purpureus", "RHS ではシノニム扱い（正名は要確認）"),
 "Nw41": (168840, "Hakonechloa macra 'Albostriata'", "RHS ではシノニム扱い（同じページの別名に 'Albolineata'・'Albo Striata' がある。正名は要確認）"),
 "Nw42": (269844, "Heuchera 'Melting Fire'", "RHS は種を書かず Heuchera 'Melting Fire'（マスターは Heuchera americana）"),
 "Nw43": (344849, "Heuchera sanguinea 'Coral Petite'", ""),
 "Nw44": (219967, "Heuchera 'Chinook'", "名前だけの登録"), "Nw46": (135697, "Heuchera 'Cherries Jubilee'", "名前だけの登録"),
 "Nw47": (162008, "Heuchera 'Vesuvius'", "名前だけの登録"),
 "Nw48": (57716, "Filipendula vulgaris 'Multiplex' (d)", "'Flore Pleno'（7227）・'Plena'（57717）は RHS でシノニム扱い"),
 "Nw49": (102492, "Festuca glauca 'Golden Toupee'", ""), "Nw50": (12834, "Phuopsis stylosa", ""),
 "Nw51": (23595, "Helianthus salicifolius", ""),
 "Nw52": (237092, "Helenium 'Tip Top'", "Helenium bigelovii 'Tip Top'（238476）は RHS でシノニム扱い"),
 "Nw53": (180154, "Hosta 'Pilgrim' (v)", ""), "Nw54": (72333, "Potentilla 'Emilie' (d)", ""),
 "Nw55": (112682, "Anemone × hybrida 'Whirlwind'", "品種は仮（白の八重＝'Whirlwind'）。RHS の属は Anemone のまま（Eriocapitella ではない）"),
}
# 見つからなかったもの・当てていないもの:
#   Nw07 Ajuga reptans 'Lime Glow'（'Lime Glow'・'Limeglow' とも検索に出ない。'Golden Glow' (v) 306939 は別の名前なので当てていない）、
#   Nw10 Astrantia major 'Yellow Marble'（検索に出ない）、Nw12 Astrantia major 'Star of Beauty'（'Star of Billion'・'Star of Magic' などはあるが同名はない）、
#   Nw15 Anemone hupehensis 'Diana'（同名はない。Anemone × hybrida 'Pretty Lady Diana' (Pretty Lady Series) 307607 があるが、同じ品種か分からないので当てていない）、
#   Nw27 Campanula persicifolia 'Double White'（同名はない。Campanula persicifolia double white-flowered (d) 94597 は名前だけの登録で、品種名ではないので当てていない）、
#   Nw28 Campanula trachelium 'Flore Pleno'（同名はない。八重は 'Bernice' (d) 66661、白の八重は f. alba 'Alba Flore Pleno' (d) 56583、hose-in-hose 211230 があるが別の名前）、
#   Nw45 Heuchera 'Susanna'（'Susanna'・'Suzanne' とも検索に出ない）。
