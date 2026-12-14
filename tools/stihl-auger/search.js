// STIHL エンジンオーガ用ドリル（刃）監視
// 対象: STIHLオーガ用のドリル・スクリュー・延長ロッドの単品（本体付きは除外）。予算 送料込み3万円まで
// サイト: ヤフオク・メルカリ・ジモティー（発送可は全国、引き取りのみは北海道。ジモティーは北海道か発送可のみ）
// 使い方: node tools/stihl-auger/search.js [--all]
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');

const DIR = __dirname;
const SEEN = path.join(DIR, 'seen.json');
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';

const QUERIES = [
  'STIHL オーガ ドリル', 'STIHL オーガー ドリル', 'スチール オーガ ドリル', 'スチール オーガー ドリル',
  'STIHL アースオーガ', 'スチール アースオーガー', 'スチール アースオーガ', 'STIHL オーガー', 'スチール オーガー',
  'スチール BT121 ドリル', 'スチール BT131 ドリル', 'スチール BT130 ドリル', 'スチール BT45 ドリル',
  'スチール 穴掘り ドリル', 'STIHL auger', 'スチール オーガ 刃', 'スチール オーガ 延長',
];
const MAX_PRICE = 30000; // 送料込みの総額（ヤフオクは現在価格で一次判定）

const norm = (s) => (s || '').normalize('NFKC');
const STIHL = /STIHL|(?<!ステンレス\s*)スチ[ー-]ル(?!\s*(?:製|材|パイプ|ワイヤ|ラック|棚|ウ[ー-]ル|ボ[ー-]ル|缶|ベルト|ブラシ|ケ[ー-]ス))/i;
const AUGER = /オ[ー-]?ガ(?!ナイザ)|auger|穴掘り|穴あけ|アースドリル|ア[ー-]?スドリル/i;
const DRILL = /ドリル|刃|スクリュ|ビット|延長|エクステンション|ロッド|drill/i;
const ONLY = /のみ|単品|だけ|単体|替え?刃/;
const BODY = /エンジン(?!オ[ー-]?ガ[ー-]?\s*(?:用|の)?\s*(?:ドリル|刃|スクリュ|延長))|ドリル付|刃付|本体|穴掘り機|始動|実働|不動|動作確認|cc(?![a-z])|2スト|2サイクル/i;
const NOT = /キャブ|キャブレタ|リコイル|プラグ|ガスケット|フィルタ|チェ[ー-]?ンソ|チェンソ|ソ[ー-]?チェ[ー-]?ン|MS\s*\d|刈払|刈り払|ブロワ|ヘッジ|トリマ|ヘルメット|手袋|手動|電動ドリル|ピル|粉砕|ドライバ|インパクト|振動ドリル|木工|鉄工|コンクリ/i;

function classify(title) {
  const t = norm(title);
  if (!STIHL.test(t) || !(AUGER.test(t) || /BT\s*\d/i.test(t)) || !DRILL.test(t)) return null;
  if (NOT.test(t)) return null;
  const t2 = t.replace(/BT\s*\d+[A-Z]*(?:\s*[・/、,]\s*(?:BT\s*)?\d+[A-Z]*)*\s*(?:用|対応|適合)/gi, '');
  if (BODY.test(t2) && !ONLY.test(t)) return null; // 本体・本体付きセットは除外
  return /互換|社外|汎用/.test(t) && !/純正/.test(t) ? 'compat' : 'drill';
}
const dia = (t) => { const s = norm(t); const c = s.match(/(?:φ|Φ|直径|径)\s*(\d{1,2}(?:\.\d)?)\s*cm|(\d{1,2}(?:\.\d)?)\s*cm\s*(?:径|φ|Φ)/i); if (c) return Math.round(+(c[1] || c[2]) * 10); const m = s.match(/(?:φ|Φ|直径|径)\s*(\d{2,3})|(\d{2,3})\s*(?:mm|ミリ|㎜|φ|Φ|パイ)/i); return m ? +(m[1] || m[2]) : null; };

function get(url) {
  return new Promise((resolve, reject) => {
    execFile('curl', ['-sSL', '--fail', '--max-time', '40', '-A', UA, '-H', 'Accept-Language: ja-JP', url],
      { maxBuffer: 64 * 1024 * 1024, encoding: 'utf8' },
      (err, out) => (err ? reject(new Error(`curl exit ${err.code}`)) : resolve(out)));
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
      } catch (e) { if (!/exit 22/.test(e.message)) console.error('jimoty', q, e.message); }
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
  cand = cand.filter((it) => it.price == null || it.price <= MAX_PRICE);
  for (const it of cand) it.dia = dia(it.title);
  const fresh = cand.filter((it) => showAll || !seen[it.id]);
  // ジモティーは北海道か発送可のみ
  for (const it of fresh) if (it.site === 'ジモティー' && !it.hokkaido) await jimotyDetail(it);
  const hits = fresh.filter((it) => it.site !== 'ジモティー' || it.hokkaido || it.shipOk);

  const now = new Date().toISOString();
  for (const it of fresh) if (!seen[it.id]) seen[it.id] = now;
  fs.writeFileSync(SEEN, JSON.stringify(seen, null, 1));
  hits.sort((a, b) => (a.price ?? 1e9) - (b.price ?? 1e9));
  fs.writeFileSync(path.join(DIR, 'result.json'), JSON.stringify({ at: now, candidates: cand.length, fresh: hits }, null, 1));
  const label = { drill: 'ドリル', compat: 'ドリル(社外/互換の可能性)' };
  const md = `# STIHL オーガ用ドリル ${now.slice(0, 10)}\n\n新着 ${hits.length} 件（条件内の候補 ${cand.length} 件）\n\n` +
    (hits.map((it) => `- [${label[it.kind]}${it.dia ? ' φ' + it.dia + 'mm' : ''}] ${it.site} ${it.title}\n  ${it.price != null ? it.price.toLocaleString() + '円' : '価格不明'}${it.site === 'ヤフオク' ? (it.fixed ? '（定額）' : `（現在価格・入札${it.bids}件${it.buyNow ? '・即決' + it.buyNow.toLocaleString() + '円' : ''}・終了 ${String(it.end).slice(0, 16).replace('T', ' ')}）`) : ''}${it.area ? ' / ' + it.area : ''}\n  ${it.url}`).join('\n') || '新着なし') + '\n';
  fs.writeFileSync(path.join(DIR, 'result.md'), md);
  console.log(md);
})();
