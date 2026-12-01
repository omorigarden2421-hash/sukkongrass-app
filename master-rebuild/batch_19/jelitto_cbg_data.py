# Jelitto（s11）とシカゴ植物園（s08）: 2027カタログに新しく載せる55品種（batch_19/input の Nw01〜Nw55）。
# Jelitto は 2026-12-01 にユーザーのパソコンの Chrome（Claude in Chrome）で読んだ。navigate で1ページずつ、Gaißmayer のタブと交互に、1つのサイトにつき7秒おき
#   （読み方と、やってはいけないことは batch_19/gaissmayer_data.py の冒頭）。
#   英語のサイト内検索（/index.php?lang=0&cl=search&searchparam=<語>）: 45語。0件は Iris sanguinea・Athyrium・Euonymus・Hakonechloa・Helianthus salicifolius。
#     ヒット数が多い語（Asclepias・Heuchera・Potentilla・Gaillardia aristata）は一覧の一部しか見えなかったので、品種名・種小名で検索し直した。
#   読んだ商品ページは29（29ページとも当てた）。URL は /Seed/<分類>/<名前を + でつないだもの>+Portion+s.html
#     （分類は Perennials・Ornamental+Grasses・Random+browse。名前のピリオドと引用符は落ちる。例: var. → var、fl.pl. → fl+pl）。
#   確認画面: 最初に1回（1分ほどで自動で通った）。最後の1枚 HEUCHERA sanguinea 'Coral Petite'(TM)（Nw43）でもう1回出た。タブを開き直して操作せずに置き、
#     10分ほどで自動で通って読めた（URL は /Seed/HEUCHERA+sanguinea+Coral+Petite+TM+Portion+s.html。検索結果から拾った。分類の部分がない形）。
# Jelitto の書き方（角かっこは流通名・別名）: 'Rose Barlow' は AQUILEGIA vulgaris var. stellata plena Barlow-Series 'Rose Barlow'、
#   アネモネ シルベストリスは ANEMONE sylvestris [Madonna]〔'Madonna' を種のページの流通名として書いている。品種のページは別にない〕、
#   エノテラは OENOTHERA tetragona (fruticosa ssp. glauca) [Evening Sun, Sundrops] だけ、カレックスの銅葉は CAREX comans bronze form [Bronco, Bronze Curls, Zora]、
#   カンパニュラ トラケリウムの八重は CAMPANULA trachelium fl.pl. 'Flore Pleno Mix'〔色の混合。花は semi-double。Jelitto が 2021年に発表〕、
#   カンパニュラ メディウムの八重は CAMPANULA medium flore plena 'Pink double'・'Blue double'（Life Cycle: Biennial）、
#   クレマチスは CLEMATIS hexapetala 'Mongolian Snowflakes' (angustifolia)、ガイラルディアは GAILLARDIA aristata 'Maxima Aurea' [Indian Yellow, Aurea Pura]、
#   コドノプシスは CODONOPSIS clematidea [Lilac Eyes]、シレネは SILENE alpestris (HELIOSPERMA alpestre)、セスレリアは SESLERIA nitida (glauca)、
#   ディクタムナスは DICTAMNUS albus var. purpureus (fraxinella)、フィリペンデュラは FILIPENDULA vulgaris (hexapetala)、
#   フェスツカは FESTUCA glauca (cinerea var. glauca, ovina ssp. glauca) [Varna]、フォプシスは PHUOPSIS stylosa (CRUCIANELLA) [Pretty Pink]。
# Jelitto が発表した品種（Historical の欄。育種会社 s12 と同じ扱いにできる）: カンパニュラ トラケリウム 'Flore Pleno Mix'（2021）、ヒューケラ 'Coral Petite'（2014）。
# 【要確認】
#   Nw14 アネモネ シルベストリス 'Madonna': Jelitto は種のページに [Madonna] と書いているので、このページを品種のページとして当てた（level は cultivar）。
#   Nw19 エノテラ 'Spring Gold': fruticosa ssp. glauca（tetragona）のページを、種の記述として当てた（level は species）。亜種のページなので、合わなければ外す。
#   Nw28 カンパニュラ トラケリウム 'Flore Pleno': 'Flore Pleno Mix' は色の混合（violet blue, light blue to white）。同じものとして扱ってよいかは要確認。
#   Nw24 カレックス 'Bronze Form': 種（comans）が仮。comans の銅葉なら、このページが商品そのもの。
# 種のページを当てたもの: アークトスタフィロス ウバウルシ（Nw03・Nw04）、アジュガ レプタンス（Nw06・Nw07）、アストランティア マヨール（Nw10・Nw11・Nw12）、
#   エノテラ テトラゴナ（Nw19）、カルーナ ブルガリス（Nw22・Nw23）、カンパニュラ ペルシキフォリア wild form（Nw26・Nw27）、ゲラニウム ファエウム（Nw34）、
#   シレネ アルペストリス（Nw37 'Starry Dreams'）、フィリペンデュラ ブルガリス（Nw48）、フェスツカ グラウカ（Nw49 'Golden Toupee'。種のページの Foliage: blue-green は、
#   黄葉の品種と違うので特徴の文から外した）。
#   当てていないもの: アネモネ 'Diana'（Nw15。ANEMONE hupehensis (japonica) のページはあるが、マスターの種が仮なので当てていない）、
#   エキナセア テネシエンシス（Nw18。'Rocky Top' は品種のページなので当てていない）、
#   アイリス サンギネア・アシリウム・ユオニムス・ハコネクロア・ヘリアンサス サリシフォリウス（0件）、エリカ カルネア・スピレア（該当なし）、
#   シンフィオトリクム ピロスム・アリウム 'Millenium'・カンパニュラ 'Plum Wine'（検索で該当なし）、
#   ヒューケラ 'Chinook'・'Susanna'・'Cherries Jubilee'・'Vesuvius'、ヘレニウム 'Tip Top'、ホスタ 'Pilgrim'、ポテンチラ 'Emilie'（栄養繁殖の品種。種子の会社なので探していないか、該当なし）。
# 日照の欄（Location）は記号で読めなかった。
# Jelitto の「Full sun in cool summer climates to semi-shade elsewhere」（アネモネ シルベストリス、カレックス コマンス bronze form）、土の欄の「warm」（アネモネ シルベストリス）、
#   「Drought tolerant when established」（クレマチス、ガイラルディア）、「Drought tolerating」（カレックス ロゼア）、「A drought resistant cut flower」（アスクレピアス）は
#   暑さ・乾燥に関わる記述だが、Jelitto は耐暑性の判定に使わない（記録だけ）。
# ディクタムナスのページは、用途の欄（Usage: honey-bee food …）の途中で読み取りが切れた（990字まで）。「honey-bee food plant」までを書いた。
# (試行ID のリスト, 表記, level, 原産地, 花色, 花期, ゾーン, 草姿, 花を含む高さ, 土, 日照, 特徴・用途, 原産地の日本語訳)
CHECKED = "2026-12-01"
JELITTO = [
 (["Nw02"], "AQUILEGIA vulgaris var. stellata plena Barlow-Series 'Rose Barlow'", "cultivar", None, "rose-pink", "May - July", "Z3 - Z8", "erect", "80 cm",
  "well-drained / average", "",
  "Double, spurless flowers. Cut flowers are a wonderful addition to bouquets. Flower: double. Foliage: rounded, multi-lobed, grey-green. suitable for cutting", None),
 (["Nw03", "Nw04"], "ARCTOSTAPHYLOS uva-ursi", "species", "North America, North Eurasia", "white-rose", "March - May", "Z2 - Z8", "stoloniferous / bushy / evergreen", "5 cm",
  "dry / average", "", "Red berries. medicinal plant / groundcover; for the rock garden", "北アメリカ、ユーラシア北部"),
 (["Nw06", "Nw07"], "AJUGA reptans", "species", "Europe, Iran, Caucasus", "blue", "May - June", "Z3 - Z9", "stoloniferous / mat-forming / evergreen", "15 cm",
  "moist / average", "", "First year flowering. medicinal plant / groundcover; honey-bee food plant", "ヨーロッパ、イラン、コーカサス"),
 (["Nw08"], "ASCLEPIAS tuberosa", "cultivar", "North America", "orange", "June - August", "Z3 - Z8", "deep roots", "70 cm",
  "gritty / well-drained / rocky / average", "",
  "A drought resistant cut flower with decorative seed pods. Do not allow the seedlings to become too root bound, they can suffer from over watering. "
  "First year flowering. Foliage: dark green, hairy stems and leaves, lanceolate. Spacing between Plants: 60 cm. decorative fruit / medicinal plant; suitable for cutting",
  "北アメリカ"),
 (["Nw10", "Nw11", "Nw12"], "ASTRANTIA major", "species", "Central and East Europe", "white, pink veined", "June - August", "Z5 - Z7", "", "60 cm",
  "moist / average", "", "Perennial Plant of the Year 2005 in Sweden. honey-bee food plant / suitable for cutting", "ヨーロッパ中部・東部"),
 (["Nw13"], "ADENOPHORA liliifolia", "cultivar", "East Central and East Europe to Siberia and Manchuria: moist meadows, shrubby areas, woodland edges.", "light blue",
  "July - August", "Z3 - Z7", "erect / clumping / sturdy", "100 cm", "lime-loving, calcareous / moist / humus rich, fertile", "",
  "Beautiful, fragrant blue bells on tall stems. Cut the fragrant flowers for indoor use. Foliage: deep green, rounded to heart shaped basal leaves, lanceolate stem leaves. "
  "Spacing between Plants: 45 cm. suitable for cutting", "ヨーロッパ中東部・東部からシベリア・満州の湿った草地・低木地・林縁"),
 (["Nw14"], "ANEMONE sylvestris [Madonna]", "cultivar", "Europe to the Caucasus", "white", "April - June", "Z3 - Z9", "stoloniferous", "30 cm",
  "dry / lime-loving, calcareous / humus rich, fertile / poor, lean / warm", "",
  "Sweet smelling, pure white blossoms and wooly seed heads, large flowering. Good candidate for seasonal groundcover for planting among early-flowering spring bulbs. "
  "Full sun in cool summer climates to semi-shade elsewhere. Foliage: palmate (3-5 parts). Spacing between Plants: 40 cm. toxic plant / groundcover; honey-bee food plant",
  "ヨーロッパからコーカサス"),
 (["Nw19"], "OENOTHERA tetragona (fruticosa ssp. glauca) [Evening Sun, Sundrops]", "species", "Eastern North America", "golden", "June - August", "Z4 - Z8", "erect", "50 cm",
  "dry / well-drained", "",
  "Award of Garden Merit (A.G.M.) from the Royal Horticultural Society. Golden buds tinged with red. Cut flower candidate. Saucer-shaped blooms. First year flowering. "
  "Foliage: medium green, oblong. Spacing between Plants: 50 cm. groundcover; suitable for cutting", "北アメリカ東部"),
 (["Nw21"], "ERIGERON speciosus 'Grandiflorus'", "cultivar", None, "blue colors", "June - August", "Z3 - Z9", "", "75 cm", "well-drained / average", "",
  "suitable for cutting", None),
 (["Nw22", "Nw23"], "CALLUNA vulgaris", "species", "Western North America, Azores, North and West Europe to Siberia", "bright pink", "August - September", "Z3 - Z9", "bushy",
  "30 cm", "avoid lime / dry / average", "", "medicinal plant / beneficial plant / groundcover; honey-bee food plant",
  "北アメリカ西部、アゾレス諸島、ヨーロッパ北部・西部からシベリア"),
 (["Nw24"], "CAREX comans bronze form [Bronco, Bronze Curls, Zora]", "cultivar", "New Zealand", "pale brown", "", "Z6 - Z9", "cushion-forming / clumping / compact", "30 cm",
  "dry / moist / well-drained / average", "",
  "A wonderful, finely textured grass which combines easily with other colors in the garden. Spikelets mostly obscured by bronze foliage. "
  "Full sun in cool summer climates to semi-shade elsewhere. Flower: inconspicuous. Foliage: very thin, bronze. Spacing between Plants: 45 cm. "
  "ornamental foliage plant / groundcover; for the rock garden", "ニュージーランド"),
 (["Nw25"], "CAREX rosea", "cultivar", None, "yellow-green", "May - June", "Z4 - Z8", "stoloniferous / clumping", "25 cm", "dry / moist / average", "",
  "Rosy-red flowering stigmas. Loos spikes. Drought tolerating. Foliage: graceful, narrow. ornamental foliage plant; for the rock garden", None),
 (["Nw26", "Nw27"], "CAMPANULA persicifolia wild form", "species", None, "blue", "June - July", "Z3 - Z7", "erect", "100 cm", "dry / well-drained", "",
  "Loose flower panicles. The species has been cultivated since the 16th century. honey-bee food plant", None),
 (["Nw28"], "CAMPANULA trachelium fl.pl. 'Flore Pleno Mix'", "cultivar", "Selection. Species in Europe, North Africa, Siberia, open woodlands, forrest margins.",
  "violet blue, light blue to white", "July - September", "Z3 - Z9", "", "80 cm", "dry / average", "",
  "Medium-high bellflower for light shade and semi-shade. Full sun is accepted with sufficient moisture. Valuable seedling for native-plant gardens. "
  "Self seeding at suitable locations. Preferres average, calcareous soils with shrubs and grasses. Introduced by JELITTO PERENNIAL SEEDS in 2021. Flower: semi-double. "
  "Foliage: Entire, ovate to ovate-lanceolate, dentate, green. suitable for cutting", "選抜。種はヨーロッパ・北アフリカ・シベリアの明るい林・林縁"),
 (["Nw30"], "CAMPANULA medium flore plena 'Pink double'", "cultivar", "Cultivar", "pink", "May - August", "Z5 - Z9", "erect / clumping / bushy", "70 cm",
  "average / humus rich, fertile", "", "Life Cycle: Biennial. Flower: double. suitable for cutting", None),
 (["Nw31"], "CAMPANULA medium flore plena 'Blue double'", "cultivar", "Cultivar", "blue", "May - August", "Z5 - Z9", "erect / clumping / bushy", "70 cm",
  "average / humus rich, fertile", "", "Life Cycle: Biennial. Flower: double. suitable for cutting", None),
 (["Nw32"], "CLEMATIS hexapetala 'Mongolian Snowflakes' (angustifolia)", "cultivar", "Selection. Mongolia, eastern Siberia, Korea, China: slopes, dunes, grassy areas.", "white",
  "May - August", "Z5 - Z9", "", "60 cm", "average / humus rich, fertile", "",
  "Plant Select, contact Plant Select for legal use of ® names. Vigorous, herbaceous Clematis with uncountable pure white flowers. Easy and undemanding in the garden. "
  "Drought tolerant when established. Suitable for natural landscaping. Use for low maintenance plantings. Foliage: Pinnatisect, linear lancealote to elliptic, green. "
  "Spacing between Plants: 30 cm. decorative fruit; honey-bee food plant / for the rock garden", "選抜。モンゴル、シベリア東部、朝鮮半島、中国の斜面・砂丘・草地"),
 (["Nw33"], "GAILLARDIA aristata 'Maxima Aurea' [Indian Yellow, Aurea Pura]", "cultivar", "Cultivar. Origin western North-America: pairie.", "pure yellow", "June - September",
  "Z3 - Z9", "erect", "75 cm", "dry / well-drained / average / poor, lean", "",
  "Suitable for natural landscaping. Attractive for butterflies and other pollinators. Use for low maintenance plantings. "
  "Drought tolerant/ for xeriscaping/ waterwise design when established. Deer and rabbit resistant. Abundant and long lasting flowering. Use for low maintenance plantings. "
  "Easy to grow. First year flowering. Foliage: entire, oblong to lanceolate, partially lobed, hairy, gray-green. Spacing between Plants: 60 cm. suitable for cutting",
  "園芸品種。もとの種は北アメリカ西部の草原"),
 (["Nw34"], "GERANIUM phaeum", "species", None, "dark purple", "May - September", "Z5 - Z8", "", "60 cm", "moist / average", "", "groundcover", None),
 (["Nw35"], "GENTIANA triflora var. japonica", "cultivar", "East Asia, Japan, Korea, Kuril Islands, Sakhalin: mountainous regions.", "bright blue", "August - September",
  "Z5 - Z9", "erect", "80 cm", "avoid lime / acidic / well-drained / average / humus rich, fertile", "",
  "GENTIANA triflora var. japonica has strong upright growing stems, axillary bell-shaped flowers, blue to light blue, 6cm high. "
  "Prefers semi-shaded, moist, humus, lime-free locations. Optimal cut flower with long shelf life. Requires similar conditions as GENTIANA scabra. "
  "Foliage: elliptic basal leaves, decussate, strong green. Spacing between Plants: 40 cm. suitable for cutting", "東アジア（日本、朝鮮半島、千島列島、サハリン）の山地"),
 (["Nw36"], "CODONOPSIS clematidea [Lilac Eyes]", "cultivar", "Central Asia", "soft blue", "June - July", "Z3 - Z7", "erect", "50 cm", "moist / well-drained", "",
  "2,5 cm soft china blue, bell-shaped blossoms with orange and maroon centers. Surprising combination of colors. Initially erect twining stems but sprawling eventually. "
  "First year flowering. Foliage: lanceolate to ovate, greyish-green. Spacing between Plants: 50 cm. for the rock garden", "中央アジア"),
 (["Nw37"], "SILENE alpestris (HELIOSPERMA alpestre)", "species", None, "white", "June - August", "Z4 - Z8", "", "15 cm", "moist", "", "groundcover; for the rock garden", None),
 (["Nw39"], "SESLERIA nitida (glauca)", "cultivar", None, None, "June - August", "Z4 - Z8", "clumping / evergreen / wintergreen", "60 cm",
  "dry / lime-loving, calcareous / average", "", "Foliage: blue-grey. ornamental foliage plant", None),
 (["Nw40"], "DICTAMNUS albus var. purpureus (fraxinella)", "cultivar", "Europe and Asia", "soft pink with dark veines", "May - June", "Z3 - Z8", "erect / vigorous", "80 cm",
  "well-drained / average", "",
  "Award of Garden Merit (A.G.M.) from the Royal Horticultural Society. This long-lived member of the citrus family has shiny green foliage with a fruity fragrance when "
  "crushed, but the resins can cause dermatitis. White roots. Attracts honey bees. Purple buds. TCM plant. Grown in gardens since the Roman Empire. "
  "Foliage: shiny green leaflets. Spacing between Plants: 80 cm. medicinal plant; honey-bee food plant", "ヨーロッパとアジア"),
 (["Nw42"], "HEUCHERA americana 'Melting Fire'", "cultivar", None, "whitish", "June - August", "Z3 - Z9", "", "40 cm", "average", "",
  "Fleuroselect Award Winner. Healthy and uniform habit. First year flowering. Foliage: heavily curled, bronze-reddish. "
  "ornamental foliage plant / groundcover; for the rock garden / suitable for cutting", None),
 (["Nw43"], "HEUCHERA sanguinea 'Coral Petite'(TM)", "cultivar", None, "brilliant dark red", "May - July", "Z3 - Z8", "compact / evergreen", "30 cm", "average", "",
  "Brilliant dark red bellflowers, dense blossom panicles, abundant flowering. Introduced by JELITTO PERENNIAL SEEDS in 2014. "
  "groundcover; for the rock garden / suitable for cutting / flowering pot plant", None),
 (["Nw48"], "FILIPENDULA vulgaris (hexapetala)", "species", None, "white", "May - June", "Z2 - Z7", "", "45 cm", "moist / boggy", "", "suitable for cutting", None),
 (["Nw49"], "FESTUCA glauca (cinerea var. glauca, ovina ssp. glauca) [Varna]", "species", None, None, "May - June", "Z4 - Z7", "clumping", "25 cm", "", "",
  "Variable. for the rock garden", None),
 (["Nw50"], "PHUOPSIS stylosa (CRUCIANELLA) [Pretty Pink]", "cultivar", None, "purple-rose", "May - August", "Z5 - Z9", "stoloniferous", "20 cm", "dry / average", "",
  "groundcover; honey-bee food plant", None),
]
AUTUMN = {}
CBG = {}
# シカゴ植物園 Plant Evaluation Notes（試験地は USDA 5b）。pdftotext -raw で読んだ（scratchpad の b19_raw/cbg）。
#   no39 A Comparative Study of Ferns（シダ）に Athyrium 'Wildwood Twist' が入っている。総合評価は星5つ（excellent）〜1つ（very poor）。
#   no38 屋上緑化の試験（Asclepias tuberosa など）は、育て方が特殊なので使っていない。no25 Anemone の 'Whirlwind' は、Nw55 の品種が仮なので入れていない。
#   ほかに確かめた号: no10 Clematis・no21 Coral Bells・no22 Geraniums・no26 Sundrops・no31 Bellflower・no36 Asters（55品種は入っていないか、上の理由で使っていない）。
# 試行ID: (報告での表記, level, 草丈 in, 株幅 in, 秋の葉色, 切り戻し, 草姿, メモ)
CBG_V = {
 # 引き継ぎメモには「星2つ」とあったが、Table 1 を読み直すと 'Wildwood Twist' は HHHH（★4）。HH（★2）は次の行の A. otophorum（2026-12-01 に確かめた）
 "Nw05": ("Athyrium niponicum var. pictum 'Wildwood Twist'", "cultivar", 20, 30, None, None, "spreading",
          "総合評価 ★4（good）。試験は 2002〜2014年。葉は silvery green と purple。新しい葉は開ききるまで銅色で、そのあと銀色がかった灰緑になり、軸に紫が入る。"
          "立つ葉と低く弓なりの葉がまじり、外側の葉は地面につく。名前にあるような葉のねじれは見られなかった。"
          "2007年と2010年の7月に、強い暑さと乾燥で株が開いたり平らになったりした。2003年にはすべての葉がウサギに食べられた（no39）"),
}
