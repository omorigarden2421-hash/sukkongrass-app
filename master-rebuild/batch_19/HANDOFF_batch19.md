# 19個目のまとまり（2027カタログに新しく載せる55品種）引き継ぎ　2026-12-01

## 何をしているか
- 在庫表（`Downloads/在庫表_ハウス棚卸し_カタログ判定_2026-11-26.xlsx`）と、手書きの印が入ったスキャン（`Downloads/20261201132548.pdf`）から、2027カタログの掲載品種を決めた。
  掲載 973品種＝2026掲載で×なし 897＋棚卸しに数がない 18＋赤の○ 31＋鉛筆の○ 20＋ck 7（赤6・鉛筆1）。×で外れるのは 1332 アイリス 'ブラックフォーム' だけ。
- そのうち今のマスター（916品種）にないのが 58品種。アヤメの白花3行（アイリス 白花(アヤメ)・アヤメ 白花・野の花 きれいなアヤメ）とスギゾスティリス コーラルは保留（ユーザー 12/1）。
  残り **55品種** を、これまでと同じ手順で文献から埋める（ユーザー：「データを埋めて欲しい。やり方は他のセクションを参照して」）。
- ユーザーの決定（12/1）：鉛筆の○も掲載、ck は掲載、棚卸しに数がない18品種は掲載、「アイリス(品種不明)」は「アイリス サンギネア 白花」にする。
- 一覧と確認シート：`ClaudeWork/2027カタログ_データのない品種_1201.xlsx`、`ClaudeWork/2027カタログ_確認シート_1201.xlsx`

## 済んだこと
- 入力：`batch_19/input/Nw01〜Nw55.json`（`batch_19/make_input19.py` で作る。ID の頭文字は Nw）。学名はこちらで当てた（「学名メモ」に要確認）。
  商品番号のない26品種は仮番号 9001〜9026。今のマスターの値（花時期・高さ・耐寒性など）はない。
- 取得：stauden.de・MBG・NC State・YList・Walters（fetch_all.py・fetch_walters.py。2回目の実行で取りこぼしなし）、digest も作成。
  品種のページ：stauden.de 19、MBG 13、Walters 16。
- RHS：`batch_19/rhs_ids.py`（48品種。fetch_rhs.py は 48/48）。当てていない7品種：Nw07・Nw10・Nw12・Nw15・Nw27・Nw28・Nw45。
- おぎはら：`batch_19/ogihara_data.py`（品種のページ 12、同じ種のページ 9）。楽天の商品ページ 19件を ogihara_shop.json に読み足した（ok 14、404 5）。
  読み足す前の控え：scratchpad の `ogihara_shop_before19.json`。
- シカゴ植物園：9号を確認。使えるのは no39 シダの 'Wildwood Twist'（星2つ、2007年・2010年の7月に暑さと乾燥で姿が乱れた。草丈 20 in.・株幅 30 in.・spreading）。まだデータに入れていない。
  no38 屋上緑化の試験（アスクレピアス トゥベローサなど）は育て方が特殊なので使わない。no25 の 'Whirlwind' は品種が仮なので入れていない。
- 環境省の外来種リスト：55品種とも該当なし（同じ属の別の種が載っているだけ）。
- Kew（WCVP）のデータは取得済み（scratchpad の `kew/`）。
- 仕組みの確認：Jelitto・Gaißmayer を空にした試しで、assemble_pilot.py → `batch_19/combine19.py`（combine.py をそのまま使い、下書きを batch_19 の1つに差し替える）まで通った。

## まだのこと（この順で）
1. **Jelitto・Gaißmayer（ユーザーの Chrome）**：1ページも読めていない。作業役（サブエージェント）は2時間近くタブが空のままで、原因は不明。
   こちらで直接開こうとした1回は実行の途中で中断され、結果を見ていない。つながっていたブラウザーのタブが `edge://newtab/` だった（Chrome ではなく Edge につながっている可能性）。
   明日は list_connected_browsers でつながり先を確かめ、1ページだけ開いて試す。ユーザーは「jelitto もみてね。私の Chrome もつかってね」と指示。
   書くもの：`batch_19/gaissmayer_data.py`（GAISS）、`batch_19/jelitto_cbg_data.py`（JELITTO・AUTUMN・CBG・CBG_V。CBG_V に 'Wildwood Twist' を入れる）
2. 下書きの組み立て：`python -X utf8 scripts/pilot/assemble_pilot.py batch_19/input <digest> <raw> <ClaudeWork>/下書き_新規55品種_1201.xlsx batch_19`
3. 項目ごとの読み直し（暑さ・広がり方・花色・葉色・常緑性・乾燥・土・切り花・蜜源・繁殖・冬の手入れ・管理タイプ）。assemble の DUMP_* で書き出し、scripts/tools の *_note.md の決め方で読み、各 *_reread.json に55品種ぶんを足す（916品種ぶんを消さない）
4. 原産地（kew_native.py）と北海道ブルーリスト（bluelist_match.py）。**どちらも出力の JSON を丸ごと書き直すので、出力先を変えて動かし、55品種ぶんだけ足す**
5. `batch_19/combine19.py` で新マスターと同じ列の表にする。花期・草丈は今のマスターの値がないので文献の値を入れる。耐寒性の区分は文献から作らない決まりなので、ユーザーに聞く
6. ユーザーに確かめること：仮の学名（カンパニュラ ダブルブルー・ダブルホワイトの種、カレックス ブロンズフォーム、アネモネ ダイアナ、八重咲きシュウメイギク(白)、
   アストランティア イエローマーブル、アジュガ ライムグロー、ヒューケラ スザンヌ、アネモネ シルベストリス マドンナ〔373〕と今のマスターの 'マドンナ' の関係）、耐寒性、仮番号
7. HANDOFF.md・DECISIONS.md に書き、コミットする（まだコミットしていない）

## 生データの場所（消えることがある）
`AppData/Local/Temp/claude/803dcd3d003c6b53/710342ef-b54c-433d-a4ca-f15a48b2ea78/scratchpad/` の `b19_raw`（mbg・sdb・ncsu・yl・walters・rhs・cbg）、`b19_digest.json`、`ogi19`、`kew`、`b19_test`（試しの下書きと表）、`pages`・`marks.json`（スキャンの画像と印の位置）

## 2026-12-01 夜の続き（別のセッション cb2eaad4 で）
- Jelitto・Gaißmayer を Chrome（Claude in Chrome。つながり先は Chrome と確かめた）で読んだ。navigate で1ページずつ、1つのサイトにつき7秒おき。
  「読む → 次へ移る」を sessionStorage＋eval で自動にする形は権限で止められたので使っていない。
- 検索：Gaißmayer 51語（`/web/shop/suche/produkte?filter[artikel][text_suche][werte][]=<語>`）、Jelitto 45語（`/index.php?lang=0&cl=search&searchparam=<語>`）。
- 商品ページ：Gaißmayer 16枚、Jelitto 30枚。Jelitto の URL は `/Seed/<分類>/<名前を+でつないだもの>+Portion+s.html`（分類は Perennials・Ornamental+Grasses・Random+browse。ピリオドと引用符は落ちる）。
- 確認画面：最初に両方で1回（1分ほどで自動で通った）。最後の Jelitto 1枚（HEUCHERA sanguinea 'Coral Petite'(TM)）で出て、読めていない。URL は `/Seed/HEUCHERA+sanguinea+Coral+Petite+TM+Portion+s.html`（検索結果から拾った。分類の部分がない形）。
- 生の結果：scratchpad `710342ef…/scratchpad/b19_raw/gj/`（pages.json＝ページごとの読み取り、search.md＝検索の結果と当て方のメモ）。控えを `ClaudeWork/batch19_生データ控え/` にも置いた。
- まだ：`batch_19/gaissmayer_data.py`・`batch_19/jelitto_cbg_data.py` を書く → 下書きの組み立て以降（上の「まだのこと」の2〜7）
