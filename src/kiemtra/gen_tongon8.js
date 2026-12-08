// Sinh bài tổng ôn Lớp cơ bản (いろどり 初級1 Bài 1–4, đến Buổi 8).
// Chạy trong thư mục repo: node src/kiemtra/gen_tongon8.js
// Ra: kiemtra/tongon8.json (đáp án, KHÔNG public), public/kiemtra/tongon8.html (không có đáp án).
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../..');
const DOCS = eval('(' + fs.readFileSync(R + '/public/app/data/docs.js', 'utf8').replace(/^window\.DOCS=/, '').replace(/;\s*$/, '') + ')');
const TPL = fs.readFileSync(R + '/src/kiemtra/tpl.html', 'utf8');
const ID = 'tongon8', MIN = 10;
let seed = 8; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const pick = (a, n) => shuf(a).slice(0, n);
const plain = s => String(s).replace(/<rt>.*?<\/rt>/g, '').replace(/<[^>]+>/g, '');

const V = DOCS.vocab['初級1'].filter(w => w.b >= 1 && w.b <= 4 && !/ \/ /.test(w.w) && w.r && w.r.length > 1);
const VALL = DOCS.vocab['初級1'].filter(w => w.b >= 1 && w.b <= 4 && w.r);
const GQ = DOCS.gram['初級1'].filter(p => p.bai >= 1 && p.bai <= 4 && p.qz).flatMap(p => p.qz.map(q => ({ ...q, bai: p.bai })));

// Chữ Hán: đọc cách đọc của từ có chữ Hán (gạch chân), 4 đáp án cách đọc gần giống
const HAN = V.filter(v => /[\u4e00-\u9fff]/.test(v.w));
const qKanji = pick(HAN, 6).map(v => {
  const dis = pick(VALL.filter(x => x.r !== v.r && x.r.length === v.r.length), 3).map(x => x.r);
  const opts = shuf([v.r, ...dis]);
  return { q: `<div class="sent jp"><u>${v.wr}</u></div>`, o: opts, a: opts.indexOf(v.r), ex: `${plain(v.w)} đọc là <b>${v.r}</b> – ${v.vi}.` };
});
// Từ vựng: nghĩa tiếng Việt → chọn cách đọc đúng
const qVocab = pick(V, 6).map(v => {
  const dis = pick(VALL.filter(x => x.r !== v.r), 3).map(x => x.r);
  const opts = shuf([v.r, ...dis]);
  return { q: `<div class="mean">「${v.vi}」</div>`, o: opts, a: opts.indexOf(v.r), ex: `<b class="jp">${v.wr}</b> – ${v.vi} (Bài ${v.b}).` };
});
// Ngữ pháp: lấy từ câu hỏi luyện trong mục ngữ pháp Bài 1–4
const qGram = pick(GQ, 8).map(q => {
  const correct = q.o[q.a];
  const opts = shuf(q.o);
  return { q: `<div class="sent jp">${q.q}</div>`, o: opts, a: opts.indexOf(correct), ex: q.ex };
});

const secs = [
  { name: 'Chữ Hán', ins: 'Chọn cách đọc đúng của từ được gạch chân.', qs: qKanji },
  { name: 'Từ vựng', ins: 'Chọn cách đọc đúng của từ có nghĩa như đề bài.', qs: qVocab },
  { name: 'Ngữ pháp', ins: 'Chọn đáp án đúng.', qs: qGram },
];
const N = secs.reduce((a, s) => a + s.qs.length, 0);
const key = { id: ID, title: 'Tổng ôn Lớp cơ bản · Bài 1–4', min: MIN, secs: secs.map(s => ({ name: s.name, n: s.qs.length })),
  key: secs.flatMap(s => s.qs.map(q => ({ a: q.a, ex: q.ex }))), qs: secs.flatMap(s => s.qs.map(q => plain(q.q).trim().slice(0, 120))) };
fs.writeFileSync(R + `/kiemtra/${ID}.json`, JSON.stringify(key, null, 1));
const pub = { id: ID, title: key.title, sub: `${MIN} phút · ${N} câu · Chữ Hán, từ vựng, ngữ pháp Bài 1–4 (đến Buổi 8)`, min: MIN,
  secs: secs.map(s => ({ name: s.name, ins: s.ins, qs: s.qs.map(q => ({ q: q.q, o: q.o })) })) };
const html = TPL.replace('__TITLE__', key.title).replace('__DATA__', JSON.stringify(pub, null, 0).replace(/<\//g, '<\\/'));
fs.mkdirSync(R + '/public/kiemtra', { recursive: true });
fs.writeFileSync(R + `/public/kiemtra/${ID}.html`, html);
console.log('ok', N, 'câu');
