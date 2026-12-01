# Gaißmayer（s17）: 2027カタログに新しく載せる55品種（batch_19/input の Nw01〜Nw55）。
# 2026-12-01 にユーザーのパソコンの Chrome（Claude in Chrome）で読んだ。navigate で1ページずつ、Jelitto のタブと交互に、1つのサイトにつき7秒おき。
#   サイト内検索（/web/shop/suche/produkte?filter[artikel][text_suche][werte][]=<語>）: 51語（属名か、品種名・種小名の1語）→ 商品ページ ?static 16ページ。
#   最初に確認画面（しばらくお待ちください）が1回出た。操作せずに置き、1分ほどで自動で通った。そのあとは出なかった。
#   「読む → 次へ移る」を sessionStorage と eval で自動にする形は、権限で止められたので使っていない。
#   商品ページは /web/shop/a/b/384/x/<番号>/?static で開いた。本文は先頭の約900字だけを見ている。質問への回答は読んでいない。価格・在庫は写していない。
# Gaißmayer の書き方: アリウムは Allium Hybride 'Millenium'、八重のシュウメイギクは Anemone Japonica-Hybride 'Whirlwind'、
#   八重のフィリペンデュラは Filipendula vulgaris 'Plena'（マスターは 'Multiplex'。'Plena'・'Flore Pleno' を別名として当てた）。
# 種のページを当てたもの: アジュガ レプタンス（Nw06・Nw07）、アストランティア マヨール（Nw10・Nw12）、アネモネ シルベストリス（Nw14 'Madonna'）、
#   カンパニュラ ペルシキフォリア（Nw26・Nw27）、カンパニュラ トラケリウム（Nw28）、ゲラニウム ファエウム（Nw34）、
#   ディクタムナス アルブス（Nw40。マスターは var. purpureus。Gaißmayer に var. purpureus の名のページはなく、種のページの花色が rosa）。
# 【読んだが当てていないもの】Asclepias tuberosa ssp. interior（6846。本文に「亜種 interior は、種と違ってここでは確実に冬を越す」とあり、種とは別の扱い。Nw08 は種）。
# 掲載なし・当てていないもの: アイリス サンギネア、アキレジア 'Rose Barlow'（Black・Blue・Bordeaux・Nora・White Barlow だけ）、アークトスタフィロス、アシリウム 'Wildwood Twist'、
#   アジュガ 'Pink Lightning'・'Lime Glow'（品種のページは 'Black Scallop'・'Braunherz'・'Catlin's Giant'・'Sanne'・'Tottenham' だけ）、
#   シンフィオトリクム ピロスム、アストランティア 'Yellow Marble'・'Star of Beauty'、アデノフォラ リリフォリア（Hybride 'Amethyst' だけ）、アネモネ 'Diana'、ユオニムス、
#   エキナセア テネシエンシス（'Rocky Top Hybriden' は品種のページなので当てていない）、エノテラ 'Spring Gold'（fruticosa の種のページもない）、エリカ、
#   エリゲロン 'Grandiflorus'（Speciosus-Hybride の別の品種だけ）、カルーナ、カレックス コマンス・ロゼア、カンパニュラの八重（persicifolia は 'Blue Bloomers'・'Grandiflora Alba'・
#   'Grandiflora Coerulea' だけ。trachelium は 'Alba' だけ）、カンパニュラ 'Plum Wine'・メディウム、クレマチス ヘキサペタラ、ガイラルディア 'Maxima Aurea'、
#   ゲンチアナ トリフロラ、コドノプシス、シレネ アルペストリス、スピレア、ヒューケラの6品種（18品種の一覧にない）、フェスツカ 'Golden Toupee'、ヘレニウム 'Tip Top'、
#   ホスタ 'Pilgrim'、ポテンチラ 'Emilie'。
# 試行ID: (商品ページの番号, 表記, level, 花色, 花期, 高さ, 日照, Lebensbereich, ゾーン, ナメクジ, 育種者, 表のその他, 本文から拾った文 [(field, 原文)])
CHECKED = "2026-12-01"
S3 = "sonnig, absonnig, halbschattig"
KG = "keine Gefahr"
RG = "relativ geringe Gefahr"
GF = "giftig +"
_AJU = (4545, "Ajuga reptans", "species", "lilablau", "V–VI", "15 cm", "sonnig, absonnig", "GR/Fr2-3", "Z6", KG, None, {"Wildstaude": "ja", "Wintergrün": "ja"},
        [("native_range", "Die kriechende Staude ist bei uns weit verbreitet und in Wiesen, Gebüschen und Wäldern anzutreffen."),
         ("spread_mode", "Die rasch wachsende, Rosetten bildende Staude wächst schnell zu einem geschlossenen Teppich heran."),
         ("pollinator", "Die Blüten des Günsels halten reichlich Pollen uns sehr viel Nektar bereit.")])
_AST = (10174, "Astrantia major", "species", "weißlich-rosa bis rosa", "VI–VII + IX", "50 cm–70 cm", S3, "GR/G2 Fr3", "Z6", RG, None,
        {"Wildstaude": "ja", "Schnittgeeignet": "ja"},
        [("sun", "Die große Sterndolde ist sehr gut für absonnige naturhafte Gartenpartien geeignet."),
         ("soil", "Sie mag ausreichend feuchten Boden und versamt sich."),
         ("self_seed", "Sie mag ausreichend feuchten Boden und versamt sich.")])
_CPE = (4412, "Campanula persicifolia", "species", "blau", "VI–VII", "80 cm–100 cm", "sonnig, absonnig", "GR1 Fr/G1-2", "Z3", None, None,
        {"Schnittgeeignet": "ja", "Wintergrün": "ja"},
        [("habit", "Über dichten, bodenständigen Blattrosetten erheben sich die eleganten, langblühenden Blütenstängel dieser Glockenblume."),
         ("lifespan", "Sie ist eher kurzlebig, sät sich am zusagenden Standort jedoch aus, ohne lästig zu werden."),
         ("self_seed", "Sie ist eher kurzlebig, sät sich am zusagenden Standort jedoch aus, ohne lästig zu werden.")])
GAISS = {
 "Nw06": _AJU,
 "Nw07": _AJU,
 "Nw10": _AST,
 "Nw11": (6166, "Astrantia major 'Claret'", "cultivar", "dunkelrubinrot", "VI–VII + IX", "40 cm–50 cm", "absonnig, halbschattig", "GR/G2 Fr3", "Z6", KG, "Piet Oudolf (NL)",
          {"Schnittgeeignet": "ja"},
          [("habit", "'Claret' ist nicht ganz so starkwüchsig wie weiß und rosa blühenden Sorten."),
           ("cut_flower", "Nicht nur im Staudenbeet beschert diese Astrantie Freude, sondern auch Floristen geraten ins Schwärmen ob der hervorragenden Schnittqualität!"),
           ("pruning", "Nach Rückschnitt erscheint im Herbst oftmals eine Nachblüte."),
           ("soil", "Voraussetzung ist eine ausreichende Versorgung mit Nährstoffen und mit Wasser.")]),
 "Nw12": _AST,
 "Nw14": (7426, "Anemone sylvestris", "species", "weiß", "V–VI", "20 cm–40 cm", S3, "Fr/SH/GR1-2", "Z4", KG, None,
          {"Giftklasse": GF, "Duftend": "ja", "Wildstaude": "ja", "Schnittgeeignet": "ja"},
          [("spread_mode", "Die Ausläufer treibende Anemone für warme, kalkreiche Böden hat zart duftende Blüten und charakteristische wollige Samenstände."),
           ("soil", "Die Ausläufer treibende Anemone für warme, kalkreiche Böden hat zart duftende Blüten und charakteristische wollige Samenstände."),
           ("drought", "Trotz ihres \"schattigen\" Namens verträgt sie Trockenheit und Sonne hervorragend.")]),
 "Nw17": (758, "Allium Hybride 'Millenium'", "cultivar", "rotviolett", "VII–IX", "30 cm–40 cm", "sonnig", "B/Fr1-3", "Z5", None, "Mark McDonough (US)",
          {"Schnittgeeignet": "ja"},
          [("self_seed", "Diese Sorte sät sich nicht selber aus."),
           ("pollinator", "Die Blüten werden begeistert von Bienen und Schmetterlingen besucht - das Summen der zahlreichen Insekten ist zur Blütezeit in unseren Beständen "
                          "nicht zu überhören."),
           ("foliage", "Das kräftige dunkelgrüne Laub hat eine hervorragende Substanz und bleibt den ganzen Sommer über attraktiv."),
           ("drought", "Ein sehr wertvoller spätblühender Lauch für vollsonnige Plätze, der bestens mit mageren Standorten und Trockenheit zurechtkommt."),
           ("winter", "Auch die Winterhärte ist zu loben.")]),
 "Nw26": _CPE,
 "Nw27": _CPE,
 "Nw28": (5632, "Campanula trachelium", "species", "blauviolett", "VII–VIII", "80 cm–100 cm", S3, "GR/G/Fr1-2", "Z3", None, None,
          {"Wildstaude": "ja", "Schnittgeeignet": "ja"},
          [("self_seed", "Hübsche nesselblättrige Waldstaude, die sich stark über Selbstaussaat verbreitet und mit Trockenheit gut zurechtkommt."),
           ("drought", "Hübsche nesselblättrige Waldstaude, die sich stark über Selbstaussaat verbreitet und mit Trockenheit gut zurechtkommt."),
           ("sun", "Sie eignet sich auch für beschattete Wildblumenwiesen, büßt jedoch im tiefen Schatten ihre Standfestigkeit ein."),
           ("pruning", "Gegen kräftiges Versamen ggf. die Samenstände entfernen."),
           ("native_range", "In der Natur ist die Nessel-Glockenblume in Gebüschen und lichten Wäldern häufig anzutreffen.")]),
 "Nw34": (2027, "Geranium phaeum", "species", "braunviolett", "V–VII", "50 cm–70 cm", "absonnig, halbschattig", "Fr/GR2", "Z5", None, None, {"Wildstaude": "ja"},
          [("drought", "Die üppig blühende, straff aufrechte Staude verträgt viel Trockenheit und ist besonders für schwierig zu bepflanzende schattige, trockene Plätze "
                       "zu empfehlen."),
           ("habit", "Die üppig blühende, straff aufrechte Staude verträgt viel Trockenheit und ist besonders für schwierig zu bepflanzende schattige, trockene Plätze "
                     "zu empfehlen."),
           ("foliage", "Das Laub treibt früh aus und bildet später eine dichte Decke."),
           ("self_seed", "Durch reichliche Selbstaussaat ist Geranium phaeum zur Verwilderung gut geeignet."),
           ("pruning", "Wer dies vermeiden möchte, sollte die Pflanze unmittelbar nach der Blüte komplett zurückschneiden. Das Laub treibt in kurzer Zeit wieder neu aus.")]),
 "Nw39": (4607, "Sesleria nitida", "cultivar", "hellgrün", "IV–V", "30 cm–60 cm", "sonnig", "Fr/St/FS1", "Z5", KG, None, {"Wintergrün": "ja"},
          [("native_range", "Das sonnenhungrige Gras aus Italien ist bei uns gut winterhart."),
           ("winter", "Das sonnenhungrige Gras aus Italien ist bei uns gut winterhart."),
           ("foliage", "Mit seinen blaugrau bereiften Blättern ist es das ganze Jahr über attraktiv."),
           ("soil", "Am besten gedeiht Sesleria nitida in voller Sonne auf durchlässigen, eher trockenen Böden."),
           ("drought", "Dieses sehr trockenheitsverträgliche Gras eignet sich für einen Garten, in dem auf anspruchslose und sehr pflegeleichte, dennoch aber lange "
                       "attraktive Pflanzen großen Wert gelegt wird."),
           ("function_type", "Auch für Dachgärten ist dieser zählebige Geselle gut geeignet."),
           ("evergreen", "In milden Wintern ist Sesleria nitida wintergrün."),
           ("pruning", "Im Gegensatz zu anderen wintergrünen Gräsern sollte es aber im Frühjahr bodennah zurückgeschnitten werden.")]),
 "Nw40": (6337, "Dictamnus albus", "species", "rosa", "VI–VII", "80 cm–100 cm", "sonnig", "Fr/SH/FS/GR1", "Z3", RG, None,
          {"Giftklasse": "schwach giftig (+)", "Duftend": "ja", "Wildstaude": "ja"},
          [("soil", "In einem kalkigem, durchlässigen Boden, an einem warmen, sonnigen Platz gedeiht der Diptam besonders gut."),
           ("lifespan", "Dort kann die extrem langlebige Pflanze, die nach anfänglich zögerlicher Entwicklung mit jedem Jahr schöner wird, ein Leben lang stehen bleiben."),
           ("fragrance", "Bei starker Sonne ist der Diptam freigiebig mit seinem herben aber auch zitronigem Aroma."),
           ("pollinator", "In der Fachliteratur wird das Nektar- und Pollenangebot als gut bzw. mittel eingeschätzt. Honigbienen und Hummeln bestäuben die Blüten.")]),
 "Nw41": (4351, "Hakonechloa macra 'Albostriata'", "cultivar", "grünlich", "VII–VIII", "30 cm–50 cm", "absonnig, halbschattig", "GR/Fr/St2-3b", "Z7", KG, "Masato Yokoi (JP)",
          {"Blattfarbe": "gelb panachiert", "Schnittgeeignet": "ja"},
          [("foliage", "Seine gelblich-weiß gestreiften Blätter und bogig überhängenden, lockeren Blütenrispen wirken durch die helle Farbe erfrischend und leuchten an "
                       "sonst dunkleren Stellen."),
           ("habit", "Im Topf wirkt es durch seine überhängende Wuchsform sensationell."),
           ("winter_protection", "Achten Sie darauf, dass Hakonechloa macra 'Albostriata' im Kübel geschützt und kühl (0-5 °C) überwintert werden sollte.")]),
 "Nw48": (3521, "Filipendula vulgaris 'Plena'", "cultivar", "weiß, gefüllt", "VI–VII", "15 cm–40 cm", "sonnig", "Fr/SH1b", "Z3", KG, None, {"Schnittgeeignet": "ja"},
          [("soil", "Die gefüllt blühende Sorte der Wildart liebt einen sonnigen, eher trockenen Standort."),
           ("cut_flower", "Wie schon Vilmorin 1879 in seiner \"illustrierten Blumengärtnerei\" vermerkte, eignen sich die Blüten hervorragend zum Schnitt: "
                          "\"Ihre Blumen schicken sich vortrefflich für die Bouquetbinderei.\""),
           ("habit", "Wie bei vielen anderen Gefülltblühern dauert auch hier die Blüte wesentlich länger als bei der Wildform."),
           ("pruning", "Nach zeitigem Rückschnitt teilweise remontierend.")]),
 "Nw50": (12989, "Phuopsis stylosa", "cultivar", "rosa", "VI–VIII", "20 cm", S3, "GR1-2 Fr2", "Z5", KG, None, {"Duftend": "ja"},
          [("spread_mode", "Der stark wachsende Scheinwaldmeister bildet bis 30 cm lange Triebe, die hier und da an den Blattknoten wurzeln. Mit dieser Methode breitet sich "
                           "Phuopsis stylosa mattenbildend aus, was in bestimmten Gartensituationen durchaus wünschenswert sein kann."),
           ("soil", "Als Standort sagt der Staude ein frischer bis trockener, sonniger Platz zu, mit leichtem, durchlässigem Boden."),
           ("sun", "Phuopsis ist sehr anpassungsfähig, solange man ihn nicht in den tiefen Schatten pflanzt."),
           ("pruning", "Ein bodennaher Rückschnitt nach der Blüte fördert einen baldigen Neuaustrieb."),
           ("fragrance", "Besonders nach Regengüssen entströmt den attraktiven Blütenköpfen und den Blättern ein herber Duft.")]),
 "Nw51": (6782, "Helianthus salicifolius", "cultivar", "gelb", "X–XI", "200 cm–250 cm", "sonnig", "Fr1-2 B2", "Z4", None, None, {"Schnittgeeignet": "ja"},
          [("habit", "Die aparte Solitärstaude hat mit ihrem schmalen Laub eine sehr ornamentale Wirkung."),
           ("habit", "In kühleren Gegenden kommt sie nur in sehr langen, warmen Sommern zur Blüte."),
           ("native_range", "In ihrer Heimat Nordamerika wächst Helianthus salicifolius vor allem in trockenen Hochgras-Prärien."),
           ("soil", "Auch im Garten sollte sie möglichst trocken stehen, da sie auf eher schweren, zu nährstoffreichen Böden recht standschwach und dann für eine Stütze "
                    "sehr dankbar ist.")]),
 "Nw55": (4199, "Anemone Japonica-Hybride 'Whirlwind'", "cultivar", "reinweiß, gefüllt", "VIII–X", "90 cm–120 cm", S3, "GR/Fr/B2", "Z6", RG, "Vick and Sons (US) 1887",
          {"Giftklasse": GF, "Schnittgeeignet": "ja"},
          [("parentage", "Die von James Wick & Sons (1887) aus den USA stammende historische Sorte hat eine gefüllte, bewegt wirkende, reinweiße Blüte - häufig mit "
                         "propellerartig verdrehten inneren Blütenblättern."),
           ("cut_flower", "Die Blüten sind sehr haltbar, deshalb ist diese Sorte für den Schnitt besonders empfehlenswert."),
           ("habit", "Sie hat eine mittlere bis späte Blütezeit.")]),
}
