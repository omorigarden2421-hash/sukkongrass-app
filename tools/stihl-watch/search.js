// STIHL クイックテンショナー仕様スプロケットカバー（純正品番 1121 640 1700）監視
// 対象: カバー単品 / テンショニングギア付き / 部品取り本体（026C・MS260C・MS270C・MS280C）
// サイト: ヤフオク・メルカリ・ジモティー（部品は発送前提なので全国。ジモティーは北海道か発送可のみ）
// 使い方: node tools/stihl-watch/search.js [--all]
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');

const DIR = __dirname;
const SEEN = path.join(DIR, 'seen.json');
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';

const QUERIES = [
  'STIHL クイックテンショナー', 'スチール クイックテンショナー', 'スチール クイックチェンテンショナー',
  'スチール スプロケットカバー', 'スチール クラッチカバー',
  'STIHL MS260C', 'STIHL MS270C', 'STIHL MS280C', 'STIHL 026C',
  '11216401700', '1121 640 1700', '1135 660 3000',
  'スチール MS260C', 'スチール MS270C', 'スチール MS280C', 'スチール 026C',
];

// 価格の上限（ユーザーの相場感に少し余裕を持たせる）
const MAX_PART = 8000;   // カバー単品・ギア付き（相場 3,000〜7,000円）
const MAX_BODY = 12000;  // 部品取り本体（相場 5,000〜10,000円）

const norm = (s) => (s || '').normalize('NFKC');
const PART_NO = /1121\s*[ー-]?\s*640\s*[ー-]?\s*1700|11216401700/;
const GEAR_NO = /1135\s*[ー-]?\s*660\s*[ー-]?\s*3000|11356603000/;
const TENSIONER = /クイック\s*(?:チェ[ー-]?ン|チェーン)?\s*テンショナ|クイックチェ.?ンアジャスタ|quick\s*chain|quick\s*tension/i;
const COVER = /スプロケット\s*カバー|クラッチ\s*カバー|チェ[ー-]?ン\s*カバー|サイド\s*カバー|sprocket\s*cover|clutch\s*cover/i;
const MODEL_C = /(?:MS\s*)?(?:260|270|280)\s*[ー-]?\s*C(?![a-z])|(?<!\d)026\s*[ー-]?\s*C(?![a-z])/i;
const MODEL_ANY = /(?:MS\s*)?(?:260|270|280)(?!\d)|(?<!\d)026(?!\d)/i;
const STIHL = /STIHL|スチール|スチ[ー-]ル/i;
const BODY = /部品取り|ジャンク|本体|チェ[ー-]?ンソ-|チェーンソー|チェンソー/;
const NOT_PART = /ソ[ー-]?チェ[ー-]?ン|ソーチェーン|目立て|ヤスリ|やすり|オイル(?!ポンプ)|プラグ|ガソリン|混合|ヘルメット|手袋|ズボン|チャップス|防護/;

// 対象外の機種（カバーの形が違う）
const OTHER_MODEL = /(?<!\d)0(?:1[0-9]|2[1-5]|29|3[0-9]|4[0-9])\s*[ー-]?\s*C?(?![\d])|MS\s*(?:1[0-9]{2}|2[0-5]\d|26[1-9]|27[1-9]|28[1-9]|29\d|[3-9]\d{2})(?!\d)/i;
// 本体ではなく個別部品を表す言葉
const PART_WORD = /ブレーキ|キャブ|エア[ー-]?\s*フィルタ|エアクリーナ|エア[ー-]?クリーナ|プレート|スパイク|ナット|ネジ|ねじ|ボルト|マフラ|燃料|タンク|リコイル|スタータ|ハンドル|シリンダ|ピストン|クランク|点火|イグニッション|コイル|互換|社外|ガイドバ|オイルポンプ|ホース|グロメット|ガスケット|スプリング|ワッシャ|クラッチ(?!カバ)|ドラム|ベアリング|シ[ー-]ル|ダイヤフラム|プラグ|スイッチ|レバ/;

function classify(title) {
  const t = norm(title);
  if (PART_NO.test(t)) return 'cover';
  if (GEAR_NO.test(t)) return 'gear';
  if (!STIHL.test(t)) return null;
  const ours = MODEL_ANY.test(t);
  // 対象機種の記載がなく、別機種だけ書かれているものは除外
  if (!ours && OTHER_MODEL.test(t)) return null;
  if (/ナット|ネジ|ねじ|ボルト/.test(t) && !COVER.test(t.replace(/(?:ナット|ネジ|ねじ|ボルト).*/, ''))) return null;
  if ((COVER.test(t) || TENSIONER.test(t)) && (ours || TENSIONER.test(t))) {
    if (/ナット|ネジ|ねじ|ボルト/.test(t) && !/カバ[ー-]?\s*(?:のみ|単品|一式|セット|付)/.test(t)) return null;
    return 'cover';
  }
  // 部品取り本体: 対象機種のC型（またはクイックテンショナー記載）で、個別部品の出品ではないもの
  if ((MODEL_C.test(t) || (ours && TENSIONER.test(t))) && /部品取り|ジャンク|本体|チェ[ー-]?ンソ-|チェーンソー|チェンソー/.test(t) && !PART_WORD.test(t) && !/目立て|ヤスリ|やすり|ヘルメット|手袋|ズボン|チャップス|防護|(?:ソ[ー-]?チェ[ー-]?ン|ソーチェーン)(?!付)/.test(t)) return 'body';
  return null;
}

function get(url) {
  return new Promise((resolve, reject) => {
    execFile('curl', ['-sSL', '--fail', '--max-time', '40', '-A', UA, '-H', 'Accept-Language: ja-JP', url],
      { maxBuffer: 64 * 1024 * 1024, encoding: 'utf8' },
      (err, out) => (err ? reject(new Error(`${err.message.split('\n')[0]}`)) : resolve(out)));
  });
}
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getRetry(url) {
  for (let i = 0; i < 3; i++) { try { return await get(url); } catch (e) { if (i === 2) throw e; await sleep(3000); } }
}

async function yahoo() {
  const out = new Map();
  for (const q of QUERIES) {
    try {
      const html = await getRetry(`https://auctions.yahoo.co.jp/search/search?p=${encodeURIComponent(q)}&n=100&s1=new&o1=d`);
      const m = html.match(/<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>/);
      if (!m) continue;
      const items = JSON.parse(m[1])?.props?.pageProps?.initialState?.search?.items?.listing?.items || [];
      for (const it of items) {
        if (out.has(it.auctionId)) continue;
        out.set(it.auctionId, {
          site: 'ヤフオク', id: 'y:' + it.auctionId, title: norm(it.title),
          price: it.price, buyNow: it.buyNowPrice || null, fixed: !!it.isFixedPrice, bids: it.bidCount,
          freeShip: !!it.isFreeShipping, end: it.endTime,
          url: `https://auctions.yahoo.co.jp/jp/auction/${it.auctionId}`,
        });
      }
    } catch (e) { console.error('yahoo', q, e.message); }
  }
  return [...out.values()];
}

async function jimoty() {
  const out = new Map();
  for (const q of QUERIES) {
    for (const scope of ['hokkaido', 'all']) {
      try {
        const html = await getRetry(`https://jmty.jp/${scope}/sale?keyword=${encodeURIComponent(q)}`);
        for (const m of html.matchAll(/p-item-title[^>]*>\s*<a[^>]*href="(https:\/\/jmty\.jp\/([a-z]+)\/[^"]*article-([a-z0-9]+))"[^>]*>([^<]+)/g)) {
          const [, link, pref, id, title] = m;
          if (out.has(id)) continue;
          const after = html.slice(m.index, m.index + 3000);
          const pm = after.match(/([\d,]+)\s*円/);
          out.set(id, { site: 'ジモティー', id: 'j:' + id, title: norm(title).trim(), url: link, price: pm ? +pm[1].replace(/,/g, '') : null, hokkaido: pref === 'hokkaido', pref });
        }
      } catch (e) { if (!/\b404\b|error: 22/.test(e.message)) console.error('jimoty', q, e.message); }
    }
  }
  return [...out.values()];
}

async function jimotyDetail(it) {
  try {
    const html = norm(await getRetry(it.url));
    const tt = html.match(/<title[^>]*>([^<]+)<\/title>/);
    if (tt) { const mm = tt[1].replace(/｜ジモティー.*$/, '').match(/^(.*)\s\(([^)]*)\)\s*(\S+?)の/); if (mm) { it.title = mm[1].trim(); it.area = mm[3]; } }
    const text = html.replace(/<script[\s\S]*?<\/script>/g, ' ').replace(/<[^>]+>/g, ' ');
    it.shipOk = /(?:配送|発送|郵送)(?:可|可能|対応|します|いたします)|ジモティーで配送|ジモティー便|宅配|ゆうパック|ネコポス|クリックポスト|レターパック|定形外/.test(text);
  } catch (e) { console.error('jimoty detail', it.url, e.message); }
}

async function mercari(browser) {
  const out = new Map();
  const page = await browser.newPage({ locale: 'ja-JP' });
  let batch = [];
  page.on('response', async (r) => { if (r.url().includes('/v2/entities:search')) { try { batch.push(...((await r.json()).items || [])); } catch {} } });
  for (const q of QUERIES) {
    batch = [];
    await page.goto(`https://jp.mercari.com/search?keyword=${encodeURIComponent(q)}&status=on_sale&sort=created_time&order=desc`, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
    await page.waitForTimeout(2500);
    for (const it of batch) {
      if (out.has(it.id)) continue;
      const shop = it.itemType === 'ITEM_TYPE_BEYOND';
      out.set(it.id, { site: 'メルカリ', id: 'm:' + it.id, title: norm(it.name), price: +it.price, url: shop ? `https://jp.mercari.com/shops/product/${it.id}` : `https://jp.mercari.com/item/${it.id}` });
    }
  }
  await page.close();
  return [...out.values()];
}

(async () => {
  const showAll = process.argv.includes('--all');
  const seen = fs.existsSync(SEEN) ? JSON.parse(fs.readFileSync(SEEN, 'utf8')) : {};
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const [y, j] = await Promise.all([yahoo(), jimoty()]);
  const m = await mercari(browser).catch((e) => { console.error('mercari', e.message); return []; });
  await browser.close();
  console.error(`取得: ヤフオク${y.length} / メルカリ${m.length} / ジモティー${j.length}`);

  const all = [...y, ...m, ...j];
  for (const it of all) it.kind = classify(it.title);
  let cand = all.filter((it) => it.kind);
  // 価格上限（ヤフオクは現在価格で判定）
  cand = cand.filter((it) => it.price == null || it.price <= (it.kind === 'body' ? MAX_BODY : MAX_PART));
  const fresh = cand.filter((it) => showAll || !seen[it.id]);
  // ジモティーは北海道か発送可のみ
  for (const it of fresh) if (it.site === 'ジモティー' && !it.hokkaido) await jimotyDetail(it);
  const hits = fresh.filter((it) => it.site !== 'ジモティー' || it.hokkaido || it.shipOk);

  const now = new Date().toISOString();
  for (const it of fresh) if (!seen[it.id]) seen[it.id] = now;
  fs.writeFileSync(SEEN, JSON.stringify(seen, null, 1));
  const order = { cover: 0, gear: 1, body: 2 };
  hits.sort((a, b) => order[a.kind] - order[b.kind] || (a.price ?? 1e9) - (b.price ?? 1e9));
  fs.writeFileSync(path.join(DIR, 'result.json'), JSON.stringify({ at: now, candidates: cand.length, fresh: hits }, null, 1));
  const label = { cover: 'カバー/テンショナー', gear: 'テンショニングギア', body: '部品取り本体' };
  const md = `# STIHL クイックテンショナー カバー ${now.slice(0, 10)}\n\n新着 ${hits.length} 件（条件内の候補 ${cand.length} 件）\n\n` +
    (hits.map((it) => `- [${label[it.kind]}] ${it.site} ${it.title}\n  ${it.price != null ? it.price.toLocaleString() + '円' : '価格不明'}${it.site === 'ヤフオク' ? (it.fixed ? '（定額）' : `（現在価格・入札${it.bids}件${it.buyNow ? '・即決' + it.buyNow.toLocaleString() + '円' : ''}・終了 ${String(it.end).slice(0, 16).replace('T', ' ')}）`) : ''}${it.area ? ' / ' + it.area : ''}\n  ${it.url}`).join('\n') || '新着なし') + '\n';
  fs.writeFileSync(path.join(DIR, 'result.md'), md);
  console.log(md);
})();
