#!/usr/bin/env python3
# Dựng bản DÙNG THỬ (không đăng nhập) → ../demo/public
# Hiện ĐỦ danh mục mọi phần; 19/11: mỗi phần mở 1/3 đầu, Làm đề mở 2 đề đầu (21/11), còn lại KHOÁ (🔒 + popup liên hệ).
# Mục bị khoá chỉ mang tiêu đề / số đếm (dữ liệu rỗng) – nội dung thật KHÔNG được chép sang bản dùng thử.
import os, json, shutil, re
A = os.path.dirname(os.path.abspath(__file__)) + '/'
P = A + '../public/'; D = A + '../demo/public/'
if os.path.exists(D): shutil.rmtree(D)
os.makedirs(D + 'app/data')
# 2026-12-11: worker bản dùng thử lấy file tĩnh từ demo/public → phải có sẵn ảnh bìa, logo, ảnh giáo viên, sách PDF (trước đây thiếu nên ảnh bị vỡ)
for _d in ('app/media/cover', 'app/media/brand', 'app/media/gino', 'app/media/sach', 'app/media/news'):
    if os.path.isdir(P + _d): shutil.copytree(P + _d, D + _d, dirs_exist_ok=True)
def load(f):
    s = open(P + 'app/data/' + f, encoding='utf-8').read()
    return s[s.index('=') + 1:s.index(';window.EXTLINKS') if 'EXTLINKS' in s else s.rindex(';')]
def save(f, var, obj, extra=''):
    open(D + 'app/data/' + f, 'w', encoding='utf-8').write(f'window.{var}=' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + ';' + extra)
def cp(rel):
    if rel and os.path.exists(P + rel):
        os.makedirs(os.path.dirname(D + rel), exist_ok=True); shutil.copy(P + rel, D + rel)

# 19/11: mỗi phần mở 1/3 đầu (làm tròn lên); Làm đề mở 2 đề đầu (21/11: Đề 1 + Đề 2).
# File nội dung lớn (bài học, tài liệu, BTVN, media) KHÔNG chép sang bản dùng thử nữa: build ghi danh sách file được mở
# vào demo_allow.js, worker.js chỉ phục vụ đúng các file đó từ bản chính cho tên miền jft-dungthu.*
import math
third = lambda n: max(1, math.ceil(n / 3))
ALLOW = set()
def allow(rel):
    if rel and os.path.exists(P + rel): ALLOW.add(rel)
def first(xs): xs = sorted(set(xs)); return xs[:third(len(xs))]
# Slide bài giảng: mỗi cấp mở 1/3 số bài đầu
L = json.loads(load('lessons.js'))
OL = {lv: first(l['bai'] for l in L if l['lv'] == lv) for lv in dict.fromkeys(l['lv'] for l in L)}
save('lessons.js', 'LESSONS', L)
for l in L:
    if l['bai'] in OL[l['lv']]:
        for k in ('web', 'slide'): allow(l.get(k))
S = [q for q in json.loads(load('skills.js')) if q['bai'] in OL.get(q['lv'], [])]
save('skills.js', 'SKILLS', S)
# Làm đề: 21/11 anh chốt mở đủ Đề 1, Đề 2 (Đề 2 = jft-y4, Đề 29 cũ) + 1 đề nghe (Đề nghe 1) + 1 đề từ vựng (Ôn tập từ vựng & Hán tự),
# 4 đề này đưa lên đầu thành nhóm "Làm thử miễn phí" (ngay dưới Đề 1, Đề 2); các đề khác chỉ giữ tiêu đề + số câu
E = json.loads(load('exams.js'))
OPEN_EX = ['jft-y3', 'jft-y4']   # 21/12: anh chốt chỉ mở 2 đề (Đề 1, Đề 2); Đề 3 (jft-y5) và các đề khác khoá
HIDE_EX = {'jft-f1'}   # 21/11: anh bảo ẩn Đề 27 ở bản dùng thử
_by = {e['id']: e for e in E}
E = [_by[i] for i in OPEN_EX if i in _by] + [e for e in E if e['id'] not in OPEN_EX and e['id'] not in HIDE_EX]
# bản dùng thử: jft-y5 ghi "Đề 3", Đề 3 bản chính (jft-f3) ghi "Đề 4" (dòng "Nguồn: Đề 3/4 · câu x" đổi số theo)
_DT = {'jft-y5': 'Đề 3', 'jft-f3': 'Đề 4'}
for e in E:
    if e['id'] in _DT: e['title'] = _DT[e['id']]
    for q in e.get('qs', []):
        if isinstance(q.get('src'), str): q['src'] = re.sub(r'Đề ([34]) · câu', lambda m: 'Đề ' + ('4' if m.group(1) == '3' else '3') + ' · câu', q['src'])
NEX = sum(1 for i in OPEN_EX if i in _by)
for e in E[:NEX]:
    e['group'] = 'Luyện đề'
    if e['id'] in ('jft-ln1', 'jft-ln2'): e['name'] = 'nghe ' + e['id'][-1]   # thẻ hiện "Đề nghe 1/2" (không bị đọc thành "Đề 1/2")
# 23/11: Đề 2, Đề 3 (jft-y4, jft-y5) chỉ cho làm tới hết phần Nghe; phần Đọc hiểu gỡ nội dung, thay chỗ giữ lock:1 → bấm vào hiện popup "nhắn tin sensei"
LOCK_READ = {'jft-y4', 'jft-y5'}
for e in E[:NEX]:
    if e['id'] in LOCK_READ:
        for q in e['qs']:   # ảnh bài đọc vẫn mở cho bản tiếng Anh (/en giữ đủ phần đọc)
            if q.get('s') == '読解':
                for im in (q.get('imgs') or []) + [q.get('img'), q.get('gimg')]: allow(im if isinstance(im, str) else None)
        e['qs'] = [q if q.get('s') != '読解' else {'s': '読解', 'lock': 1, 't': '', 'o': [{'t': ''}]} for q in e['qs']]
save('exams.js', 'EXAMS', [e if i < NEX else {**{k: v for k, v in e.items() if k != 'qs'}, 'qs': [], 'nq': len(e['qs'])} for i, e in enumerate(E)], 'window.EXTLINKS=[];')
# Ngữ pháp (文法ノート): mỗi cấp mở 1/3 số bài đầu
G = json.loads(load('grammar.js'))
OG = {lv: first(g['bai'] for g in G if g['lv'] == lv) for lv in dict.fromkeys(g['lv'] for g in G)}
save('grammar.js', 'GRAMMAR', [g if g['bai'] in OG[g['lv']] else {**g, 'points': []} for g in G])
# Từ vựng (flashcard): mỗi cấp mở 1/3 số bài đầu; bài khác chỉ là chỗ giữ (để hiện số từ / nút bài)
VV = json.loads(load('vocab.js')); W = []
OV = {}
for w in VV['words']:
    for x in w['l']: OV.setdefault(x[0], set()).add(x[1])
OV = {k: first(v) for k, v in OV.items()}
isop = lambda x: x[1] in OV.get(x[0], [])
for w in VV['words']:
    op = [x for x in w['l'] if isop(x)]
    if op: W.append({**w, 'l': op})
    for x in w['l']:
        if not isop(x): W.append({'h': '', 'y': '', 'v': '', 'l': [x], 'lock': 1})
EXS = VV.get('ex', []); EX2 = []
for w in W:
    if not w.get('lock') and w.get('x') is not None and w['x'] < len(EXS):
        EX2.append(EXS[w['x']]); w['x'] = len(EX2) - 1
save('vocab.js', 'VOCAB', {'words': W, 'ex': EX2})
for w in W:
    if w.get('au'): allow(f"app/media/vau/{w['au']}.mp3")
# Video: mỗi khoá mở 1/3 số video đã có (video MỚI NHẤT trước – trang video mặc định mở video mới nhất)
V = json.loads(load('videos.js')); OVID = []
for sr in dict.fromkeys(v.get('series') for v in V):
    has = [v['id'] for v in V if v.get('series') == sr and (v.get('yt') or v.get('gd'))]
    if has: OVID += has[-third(len(has)):]
def vlock(v): return {**{k: x for k, x in v.items() if k != 'gd'}, 'yt': '', 'docs': [], 'slides': [], 'learn': []}
save('videos.js', 'VIDEOS', [v if v['id'] in OVID else vlock(v) for v in V])
for v in V:
    if v['id'] in OVID:
        for x in v.get('slides') or []: allow(x.get('u'))
# Tài liệu › Từ vựng / Chữ Hán: mỗi cấp mở 1/3 số bài (từ vựng) / số nhóm 20 chữ (chữ Hán)
DD = json.loads(load('docs.js'))
ODV = {k: first(w['b'] for w in v) for k, v in DD['vocab'].items()}
ODK = {k: third(math.ceil(len(v) / 20)) for k, v in DD['kanji'].items()}
gb0 = min(p['bai'] for p in DD['gram']['入門'])
save('docs.js', 'DOCS', dict(
    vocab={k: [w if w['b'] in ODV[k] else {'b': w['b'], 'w': '', 'wr': '', 'vi': ''} for w in v] for k, v in DD['vocab'].items()},
    kanji={k: [x if i < ODK[k] * 20 else {'w': '', 'wr': '', 'r': '', 'vi': ''} for i, x in enumerate(v)] for k, v in DD['kanji'].items()},
    gram={k: [p if (k == '入門' and p['bai'] == gb0) else {'bai': p['bai'], 'n': p.get('n', ''), 'p': '', 'm': ''} for p in v] for k, v in DD['gram'].items()}))
# Bài tập về nhà: mở 1/3 số buổi đầu
H = json.loads(load('hw.js')); save('hw.js', 'HW', H)
OHW = first(h['no'] for h in H)
for h in H:
    if h['no'] in OHW: allow(h.get('html')); allow(h.get('pdf'))
s = open(P + 'index.html', encoding='utf-8').read()
# Theo buổi học: mở 1/3 số tài liệu đầu (theo thứ tự hiện trên trang)
bsrc = s[s.index('const BUOI=['):s.index('function renderBuoi')]
items, cur, idx = [], None, 0
for m in re.finditer(r"\{n:(-?\d+),|\{f:'([^']+)'", bsrc):
    if m.group(1) is not None: cur, idx = m.group(1), 0
    else: items.append((f'{cur}|{idx}', m.group(2))); idx += 1
OB = items[:third(len(items))]
for _, f in OB: allow(f)
# 21/11: video kỹ năng làm bài đọc hiểu (đặt dưới nhóm 4 đề làm thử ở tab Làm đề)
DHV = 'app/media/video/DocHieuJFT_KyNang'
allow(DHV + '.mp4'); allow(DHV + '.jpg')
# media trong file HTML được mở (vd ảnh ../app/media/doc/… của tài liệu Buổi 11)
for rel in list(ALLOW):
    if rel.endswith('.html'):
        h = open(P + rel, encoding='utf-8', errors='ignore').read()
        for m in set(re.findall(r'(?<![\w/])(?:\.\./|/)?(app/media/[\w./-]+\.(?:jpg|jpeg|png|webp|gif|svg|mp3|m4a|wav|mp4))', h)): allow(m)
# media được dữ liệu bản dùng thử nhắc tới
blob = ''.join(open(D + 'app/data/' + f, encoding='utf-8').read() for f in os.listdir(D + 'app/data'))
PFX = ['app/media/cover/', 'app/media/news/', 'app/media/brand/', 'n3/', 'app/media/gino/', 'app/media/sach/']   # 23/11: sách PDF dùng thử   # 21/11: mở full JLPT N3
for root, _, fs in os.walk(P + 'app/media'):
    for f in fs:
        rel = os.path.relpath(os.path.join(root, f), P)
        if any(rel.startswith(x) for x in PFX): continue
        if rel in blob or f in blob or (('gimg' in rel or 'vau' in rel) and '"' + os.path.splitext(f)[0] + '"' in blob): ALLOW.add(rel)
open(A + '../demo_allow.js', 'w', encoding='utf-8').write(
    '// SINH RA bởi src/build_demo.py – file bản chính được phép phục vụ cho bản dùng thử (jft-dungthu.*). Đừng sửa tay.\n'
    'export default ' + json.dumps({'p': PFX, 'f': sorted(ALLOW)}, ensure_ascii=False, separators=(',', ':')) + ';\n')
DOPEN = {'les': OL, 'gram': OG, 'voc': OV, 'dv': ODV, 'dk': ODK, 'vid': OVID, 'hw': OHW, 'buoi': [k for k, _ in OB], 'ex': NEX}
FB = 'https://www.facebook.com/anh.trongg.2024/'; TT = 'https://www.tiktok.com/@anhtrong.daygino'
LOCK_CSS = '''<style>
.lockd{position:relative;opacity:.55;filter:grayscale(.35);cursor:pointer!important}.lockd *{pointer-events:none}
.lc.lockd .ttl::before,.vit.lockd .bd b::before,.ec.lockd b::before,.exb.lockd .k::before,.chip.lockd::before,.dk.lockd::before{content:"🔒 "}
.dlock{background:var(--paper);border:1.5px dashed #e3b04b;border-radius:18px;padding:26px 22px;text-align:center;margin:8px 0}
.dlock .ic{font-size:40px}.dlock b{display:block;font-size:19px;margin:6px 0}.dlock p{color:var(--muted);font-weight:600;margin:0 auto 14px;max-width:560px;line-height:1.55}
.dlock .cta{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}.dlock .cta a{border-radius:12px;padding:11px 16px;font-weight:800;text-decoration:none;color:#fff;background:#1877f2}.dlock .cta a.tt{background:#111}
#dmodal{position:fixed;inset:0;z-index:200;background:rgba(15,23,42,.5);display:none;align-items:center;justify-content:center;padding:16px}#dmodal.on{display:flex}
#dmodal .dlock{max-width:480px;width:100%;border-style:solid;box-shadow:0 20px 50px rgba(0,0,0,.3);position:relative}#dmodal .x{position:absolute;right:10px;top:6px;border:0;background:none;font-size:28px;color:var(--muted);cursor:pointer}
.vit .now.soonb{display:none}
</style>'''
PANEL = f'<div class="ic">🔒</div><b>Phần này dành cho học viên khoá học</b><p>Bản dùng thử mở <b>6 đề làm thử</b> và <b>1/3 nội dung</b> các phần khác. Vào lớp để mở toàn bộ: slide bài giảng, toàn bộ đề thi có giải thích, video bài giảng, 3.800+ từ vựng, chữ Hán, ngữ pháp, bài tập về nhà.</p><div class="dpr">Mua trọn đề thi: 5 sen</div><div class="cta"><a href="{FB}" target="_blank" rel="noopener">💬 Nhắn tin Facebook</a><a class="tt" href="{TT}" target="_blank" rel="noopener">♪ TikTok @anhtrong.daygino</a></div>'
LOCK_JS = '''<div id="dmodal"><div class="dlock"><button class="x" type="button" aria-label="Đóng">×</button>__PANEL__</div></div>
<script>(()=>{const PANEL=`<div class="dlock">__PANEL__</div>`;const M=document.getElementById('dmodal');
M.onclick=e=>{if(e.target===M||e.target.closest('.x'))M.classList.remove('on')};
document.addEventListener('click',e=>{const l=e.target.closest('.lockd');if(l){e.preventDefault();e.stopPropagation();M.classList.add('on')}},true);
const L=(el,on)=>el&&el.classList.toggle('lockd',!!on);
const panel=el=>{if(el&&!el.querySelector(':scope>.dlock'))el.innerHTML=PANEL};
let busy=false,q=false;
function apply(){q=false;busy=true;try{const O=window.DOPEN,has=(m,k,v)=>(m[k]||[]).includes(v),act=ch=>{const on=ch.find(c=>c.classList.contains('on'));return !on||on.classList.contains('lockd')};
 document.querySelectorAll('#lgrid .lc').forEach(c=>{const b=c.querySelector('[data-skill]');const[lv,bai]=b?b.dataset.skill.split('|'):[];L(c,!(b&&has(O.les,lv,+bai)))});
 document.querySelectorAll('#dDoc .bgrp .lc').forEach(c=>{const b=c.querySelector('[data-bd]');L(c,!(b&&O.buoi.includes(b.dataset.bd)))});
 if(window.DOCS&&['vocab','kanji'].includes(dTab)){const ch=[...document.querySelectorAll('#dGrps .chip')];if(ch.length){const lv=dLv[dTab];
  ch.forEach(c=>{const g=+c.dataset.g;L(c,!(dTab==='vocab'?has(O.dv,lv,g):g<(O.dk[lv]||0)))});if(act(ch))panel(document.getElementById('dBody'))}}
 document.querySelectorAll('#examList [data-ex]').forEach(b=>L(b,+b.dataset.ex>=O.ex));
 const gl=[...document.querySelectorAll('#baiGram .chip')];gl.forEach(c=>L(c,!has(O.gram,gLv,+c.dataset.b)));
 if(gl.length&&act(gl))panel(document.getElementById('gArea'));
 document.querySelectorAll('.vgrid .vit').forEach(c=>L(c,!O.vid.includes(c.dataset.vid)));
 const vl=[...document.querySelectorAll('#baiVocab .chip')];vl.forEach(c=>L(c,!has(O.voc,vLv,+c.dataset.b)));
 if(vl.length&&act(vl)){panel(document.getElementById('vArea'));const wl=document.getElementById('wl');if(wl&&wl.children.length)wl.innerHTML=''}
 document.querySelectorAll('#hwList .ec').forEach(c=>{const b=c.querySelector('[data-hw]');L(c,!(b&&O.hw.includes(+b.dataset.hw)))});
}finally{busy=false}}
new MutationObserver(()=>{if(!busy&&!q){q=true;requestAnimationFrame(apply)}}).observe(document.querySelector('main'),{childList:true,subtree:true});
apply()})();</script>'''.replace('__PANEL__', PANEL).replace('<script>(()=>{', '<script>window.DOPEN=' + json.dumps(DOPEN, ensure_ascii=False, separators=(',', ':')) + ';(()=>{', 1)
reps = [("$('#logout').onclick=()=>{location.href='/logout'};", "$('#logout').style.display='none';"),
        # 21/11: anh bảo xoá khung vàng "BẢN DÙNG THỬ", thay bằng dòng liên hệ sensei (Facebook + TikTok)
        ('<main>', f'<main><div class="dct ic"><a class="fb" href="{FB}" target="_blank" rel="noopener" title="Facebook"><svg viewBox="0 0 24 24"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.6V21z"/></svg></a><a class="tt" href="{TT}" target="_blank" rel="noopener" title="TikTok"><svg viewBox="0 0 24 24"><path d="M16.6 3h-3.1v12.2a2.7 2.7 0 1 1-2.7-2.7c.3 0 .6 0 .8.1V9.4a5.8 5.8 0 1 0 5 5.8V9a7.3 7.3 0 0 0 4.3 1.4V7.3A4.3 4.3 0 0 1 16.6 3z"/></svg></a></div>'),
        ('<title>', '<title>Dùng thử · '),
        ('</head>', LOCK_CSS + '</head>'),
        ('</body>', LOCK_JS + '</body>'),
        # JLPT N3: 21/11 anh mở FULL trong bản dùng thử (trước 12/11 chỉ hiện khung khoá) → giữ iframe n3/, worker phục vụ thư mục n3/ của bản chính
        ]
for a, b in reps:
    assert s.count(a) >= 1, a; s = s.replace(a, b, 1)
# bỏ mục đăng nhập / đăng ký tài khoản (Prometric) ở trang chủ
s2 = re.sub(r'<a class="pbtn c3"[\s\S]*?</a>\s*<a class="pbtn c4"[\s\S]*?</a>', '', s, count=1)
assert s2 != s, 'không thấy nút đăng ký / đăng nhập'; s = s2
s = s.replace('Chưa có tài khoản Prometric thì đăng ký trước, sau đó đăng nhập để đặt / xem lịch thi.', '')
s = s.replace('function ggShow(){', 'function ggShow(){return;', 1)  # bản dùng thử: không hiện popup chữ
# 19/11: nhớ video đang xem bằng khoá riêng (khoá cũ có thể trỏ vào video nay đã khoá); trắc nghiệm từ vựng không lấy từ bị khoá (rỗng) làm phương án nhiễu
s = s.replace("store.get('jftVid')", "store.get('jftVidT')").replace("store.set('jftVid',", "store.set('jftVidT',")
_o = 'const others=VOCAB.words.filter(x=>x!==tw&&'; assert _o in s; s = s.replace(_o, 'const others=VOCAB.words.filter(x=>!x.lock&&x!==tw&&')
# 19/11: anh yêu cầu bỏ popup quảng cáo ở bản dùng thử; mở link là vào thẳng màn Làm đề (thanh tab ở dưới)
s = s.replace('</body>', "<script>try{go('exam')}catch(e){}</script>\n</body>", 1)

# 21/11: bản dùng thử bỏ nút bật/tắt furigana — luôn hiện furigana
s = s.replace('</head>', '<style>#furiTg{display:none!important}</style></head>', 1)
s = s.replace('</body>', "<script>try{setFuri(true)}catch(e){document.body.classList.remove('nofuri')}</script>\n</body>", 1)
# 21/11: bỏ chọn "Thi thử như thật" — bấm đề là vào thẳng Luyện tập (chọn câu nào hiện đáp án + giải thích câu đó; có bài dở thì làm tiếp)
_m = "$('#exMode').classList.add('on')});"; assert s.count(_m) == 1; s = s.replace(_m, "startExam(exPick,'practice',dgGet(x.id,true))});")
# 22/11: anh thêm quảng cáo "Mua trọn đề thi 5 sen" — khung đầu tab Làm đề (trước nhóm Làm thử miễn phí) + dòng giá trong popup khoá
AD_HTML = (f'<div id="dAd" class="dad"><div class="dadt"><b>Học toàn bộ bộ đề và video bài giảng</b></div>'   # 23/11: anh bảo quảng cáo ít chữ
           f'<a href="{FB}" target="_blank" rel="noopener">💬 Nhắn tin sensei</a></div>')
# 23/11: popup khi bấm vào phần Đọc hiểu đang khoá của Đề 2, Đề 3
RL_HTML = (f'<div id="dRead"><div class="dlock"><button class="x" type="button" aria-label="Đóng">×</button><div class="ic">🔒</div>'
           '<b>Phần Đọc hiểu đang khoá</b><p>Bản dùng thử cho làm tới hết phần Nghe. Nhắn tin sensei để học tiếp toàn bộ bộ đề và video bài giảng.</p>'
           f'<div class="cta"><a href="{FB}" target="_blank" rel="noopener">💬 Nhắn tin sensei</a></div></div></div>')
RL_JS = ("<style>#dRead{position:fixed;inset:0;z-index:2147483000;background:rgba(15,23,42,.55);display:none;align-items:center;justify-content:center;padding:16px}#dRead.on{display:flex}"
         "#dRead .dlock{max-width:440px;width:100%;border-style:solid;box-shadow:0 20px 50px rgba(0,0,0,.3);position:relative}#dRead .x{position:absolute;right:10px;top:6px;border:0;background:none;font-size:28px;color:var(--muted);cursor:pointer}</style>"
         + RL_HTML +
         "<script>(()=>{const M=document.getElementById('dRead');M.onclick=e=>{if(e.target===M||e.target.closest('.x'))M.classList.remove('on')};"
         "const lk=k=>S&&S.items[k]&&S.items[k].lock;const R=render;render=function(){if(S&&S.mode==='exam'&&lk(S.i)){let k=S.sec;while(k>0&&lk(S.secs[k].idx[0]))k--;"
         "S.sec=k;const L=S.secs[k].idx;S.i=L[L.length-1];M.classList.add('on')}R();if(S&&S.mode==='exam')document.querySelectorAll('[data-sk]').forEach(b=>{const s=S.secs[+b.dataset.sk];"
         "if(s&&lk(s.idx[0])&&!b.dataset.lk){b.dataset.lk=1;b.insertAdjacentHTML('afterbegin','🔒 ')}})}})()</script>")
DHV_CSS = """<style>
.dad{display:flex;align-items:center;gap:14px 18px;flex-wrap:wrap;background:linear-gradient(120deg,#c42f66,#0d5a8c);color:#fff;border-radius:18px;padding:16px 20px;margin:0 0 18px;box-shadow:0 10px 26px #0d2b4026}
.dadt{flex:1 1 260px;min-width:0}.dadt small{display:block;font-weight:700;opacity:.85;font-size:13px;letter-spacing:.02em}
.dadt b{display:block;font-size:1.45rem;line-height:1.25;margin:2px 0 4px}.dadt em{font-style:normal;background:#ffe76a;color:#8a1440;border-radius:10px;padding:0 10px;margin-left:4px;white-space:nowrap}
.dadt span{display:block;font-size:14px;font-weight:600;opacity:.92;line-height:1.45}
.dad a{flex:0 0 auto;background:#fff;color:#c42f66;font-weight:800;text-decoration:none;border-radius:12px;padding:11px 18px;white-space:nowrap}
.dlock p b{display:inline;font-size:inherit;margin:0;color:#0d2b40}
.dlock .dpr{display:inline-block;background:#fff4c2;border:1.5px solid #e3b04b;color:#8a1440;border-radius:12px;padding:7px 14px;font-weight:800;margin:0 0 14px}
@media(max-width:640px){.dad{padding:14px 16px}.dadt b{font-size:1.25rem}.dad a{width:100%;text-align:center}}
.dct{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;background:#fff;border:1px solid #e3e9f0;border-radius:14px;padding:10px 14px;margin:0 0 14px;font-size:14px}
.dct b{color:#0d2b40;margin-right:2px}
.dct.ic{float:right;background:none;border:0;padding:0;margin:4px 0 0 12px;gap:8px;position:relative;z-index:2}
.dct.ic{display:flex;align-items:center}.dct.ic a{width:36px;height:36px;padding:0!important;margin:0!important;position:static!important;border-radius:50%;display:grid;place-items:center;box-shadow:0 3px 10px #0d2b4026}.dct.ic svg{width:20px;height:20px;fill:#fff}.dct.ic a:hover{transform:translateY(-1px)}.dct a{border-radius:10px;padding:7px 12px;font-weight:800;text-decoration:none;color:#fff;background:#1877f2}.dct a.tt{background:#111}
.dhv{margin:22px 0 6px}.dhvw{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:18px;align-items:start}
.dhvw video{width:100%;aspect-ratio:9/16;background:#000;border-radius:16px;display:block;box-shadow:0 8px 24px #0d2b4022}
.dhvt b{display:block;font-size:1.15rem;color:#0d2b40}.dhvt span{display:block;color:var(--muted);font-weight:600;margin-top:4px}
@media(max-width:640px){.dhvw{grid-template-columns:1fr}.dhvw video{max-width:420px;margin:0 auto}}
</style>"""
DHV_HTML = (f'<div id="dhVid" class="dhv"><div class="h2 exgh">Kỹ năng làm bài đọc hiểu</div><div class="dhvw">'
            f'<video controls playsinline preload="none" poster="{DHV}.jpg" src="{DHV}.mp4"></video>'
            '<div class="dhvt"><b>Mẹo làm đọc hiểu JFT</b><span>Video 4 phút · Anh Trọng giảng</span></div></div></div>')
# 23/11: anh bỏ video Mẹo làm đọc hiểu (DHV_HTML không chèn nữa)
# 23/11: 3 sách PDF いろどり (Chữ Hán · Từ vựng · Ngữ pháp) — bản dùng thử 10 trang đầu, nút tải về (public/app/media/sach/)
# 23/11: thay video Mẹo đọc hiểu bằng video bài giảng Buổi 1, 2 khoá cấp tốc (YouTube, bấm ảnh mới nạp khung phát) — ngay dưới nút tải sách
RV = [('d84Fa6YJixE', 'Buổi 1', 'Đọc hiểu tìm kiếm thông tin'), ('scft4YDKH_Y', 'Buổi 2', 'Đọc hiểu tìm thông tin, đoản văn')]
DHV_HTML = ('<div id="dhVid" class="drv"><div class="h2 exgh">Kỹ năng làm đọc hiểu</div><div class="drvg">' + ''.join(
    f'<div class="drvi"><button type="button" class="drvp" onclick="this.outerHTML=\'<iframe src=&quot;https://www.youtube-nocookie.com/embed/{y}?autoplay=1&amp;rel=0&amp;playsinline=1&quot; allow=&quot;autoplay; encrypted-media; picture-in-picture; fullscreen&quot; allowfullscreen></iframe>\'">'
    f'<img src="https://i.ytimg.com/vi/{y}/hqdefault.jpg" alt="" loading="lazy"><i>▶</i></button><b><small>{n}</small>{t}</b></div>' for y, n, t in RV) + '</div></div>')
DHV_CSS += """<style>
.drv{margin:0 0 18px}.drvg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.drvi{background:#fff;border:1px solid #e3e9f0;border-radius:16px;overflow:hidden;box-shadow:0 6px 18px #0d2b4012}
.drvp,.drvi iframe{display:block;width:100%;aspect-ratio:16/9;border:0;padding:0;margin:0;background:#000;position:relative;cursor:pointer}
.drvp img{width:100%;height:100%;object-fit:cover;display:block}
.drvp i{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:62px;height:62px;border-radius:50%;background:#c42f66e6;color:#fff;font-style:normal;font-size:24px;display:grid;place-items:center;box-shadow:0 6px 18px #0006}
.drvi b{display:block;padding:10px 14px 12px;color:#0d2b40;font-size:15px}.drvi small{display:inline-block;background:#fdeaf1;color:#c42f66;border-radius:8px;padding:1px 8px;margin-right:8px;font-size:12px}
@media(max-width:640px){.drvg{grid-template-columns:1fr}}
/* 23/11: nhóm Làm thử miễn phí = ô icon nhỏ, bỏ chữ giải thích */
.exg.free{display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:12px!important;margin-bottom:20px}
.exg.free .exb{min-height:0!important;height:auto!important;padding:14px 6px 12px!important;display:flex!important;flex-direction:column;align-items:center;justify-content:flex-start;gap:9px;background:#fff!important;border:1px solid #e3e9f0!important;border-radius:18px!important;box-shadow:0 4px 14px #0d2b4010!important;text-align:center}
.exg.free .exb::before,.exg.free .exb::after{display:none!important}
.exg.free .exb:hover{transform:translateY(-2px);box-shadow:0 10px 22px #0d2b4024!important;border-color:#c42f66!important}
.exg.free .exb>.k,.exg.free .exb>.sub,.exg.free .exb>.go,.exg.free .exb>.ntag{display:none!important}
.exg.free .num{position:static!important;margin:0!important;width:62px;height:62px;border-radius:18px;display:grid!important;place-items:center;color:#fff!important;background:linear-gradient(135deg,#c42f66,#0d5a8c);box-shadow:0 6px 14px #c42f6640;line-height:1!important;font-size:inherit!important}
.exg.free .num b{font-size:30px;font-weight:800;font-family:inherit;color:#fff}
.exg.free .num em{font-style:normal;font-size:13px;line-height:1;margin-bottom:-14px}
.exg.free .fr-ln .num{background:linear-gradient(135deg,#1f9e8f,#0d5a8c);box-shadow:0 6px 14px #1f9e8f40;grid-template-rows:auto auto;align-content:center;gap:2px}
.exg.free .fr-ln .num em{margin:0}.exg.free .fr-ln .num b{font-size:22px}
.exg.free .fr-rv .num{background:linear-gradient(135deg,#f0a030,#c42f66);box-shadow:0 6px 14px #f0a03040}
.exg.free .fr-rv .num b{font-size:26px;font-family:'Klee One',serif}
.exg.free .fl{font-size:13.5px;font-weight:800;color:#0d2b40;line-height:1.25}
.exg.free .exb>*:not(.num):not(.fl){display:none!important}
@media(max-width:760px){.exg.free{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}.exg.free .num{width:50px;height:50px;border-radius:15px}.exg.free .num b{font-size:24px}.exg.free .exb{padding:10px 4px 9px!important;gap:6px}.exg.free .fl{font-size:12px}}
</style>"""
SACH = [('ChuHan', 'Chữ Hán', '漢字'), ('TuVung', 'Từ vựng', '言葉'), ('NguPhap', 'Ngữ pháp', '文法')]
SACH_HTML = ('<div id="dSach" class="dsc"><span class="dsch">⬇ Tải sách PDF</span>' + ''.join(
    f'<a class="dsci" href="/app/media/sach/{k}_Irodori_DungThu.pdf" download="{k}_Irodori_DungThu.pdf" title="Tải sách {v} (PDF)"><img src="/app/media/sach/{k}.jpg" alt="">{v}</a>' for k, v, j in SACH) + '</div>')
DHV_CSS += """<style>
.dsc{display:flex;justify-content:flex-end;align-items:center;flex-wrap:wrap;gap:6px 8px;margin:0 0 10px}
.dsch{font-size:13px;font-weight:800;color:#c42f66}
.dsci{display:inline-flex;align-items:center;gap:6px;text-decoration:none;background:#fff;border:1px solid #e3e9f0;border-radius:10px;padding:4px 10px 4px 4px;color:#0d2b40;font-size:13px;font-weight:700;white-space:nowrap}
.dsci:hover{border-color:#c42f66;color:#c42f66}
.dsci img{width:22px;height:31px;object-fit:cover;border-radius:3px;box-shadow:0 1px 3px #0d2b4040}
@media(max-width:640px){.dsc{justify-content:flex-start}.dsch{width:100%}}
</style>"""
# 2026-12-11: Làm đề bản dùng thử vẽ lại theo trang chủ (nền xanh trời, chữ trắng, nút bo tròn): tiêu đề + sách + mạng xã hội gom vào 1 khối hero
def _hero():
    books = ''.join(f'<button type="button" class="dhr-bk" data-pdf="/app/media/sach/{k}_Irodori_DungThu.pdf" data-pt="{v}"><img src="/app/media/sach/{k}.webp" alt=""><span><b>{v}</b><small>{j} · 10 trang đầu · xem trực tiếp</small></span></button>' for k, v, j in SACH)
    teacher = ('<div class="dhr-t"><img class="dhr-tp" src="/app/media/gino/gv_cutout.webp" alt="Thầy Vương Trọng Anh">'
               '<div class="dhr-tc"><b>Vương Trọng Anh</b><small>Trọng Anh sensei · Luyện thi JFT-Basic &amp; Tokutei Gino</small>'
               '<ul><li>JLPT N1 · Boki 3 · IT Passport</li><li>Học bổng MEXT · ĐH Giáo dục Osaka</li><li>Tốt nghiệp xuất sắc · ĐH Hà Nội</li></ul></div></div>')
    return ('<div id="dHero" class="dhr"><div class="dhr-g"><div class="dhr-l"><div class="dhr-k"><i></i><i></i><i></i><i></i><span>Bản dùng thử · <span class="jp">模擬試験</span></span></div>'
            '<h2>Làm đề thi thử <mark>JFT-Basic</mark></h2>'
            '<p class="dhr-p">Làm thử miễn phí · chấm điểm ngay · xem giải thích từng câu</p>'
            f'<div class="dhr-soc"><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{TT}" target="_blank" rel="noopener">TikTok</a></div></div>'
            + teacher + '</div>'
            '<div class="dhr-bh">📖 Xem sách PDF</div><div class="dhr-books">' + books + '</div></div>')
HERO_HTML = _hero()
DESIGN_CSS = """<style>
#exam .topbar{display:none!important}
main:has(#exam.on) > .dct.ic{display:none!important}
.dhr{position:relative;overflow:hidden;color:#fff;border-radius:28px;padding:30px 32px 26px;margin:0 0 22px;background:radial-gradient(520px 300px at 62% 40%,rgba(255,255,255,.55) 0,rgba(255,255,255,0) 70%),radial-gradient(640px 460px at 8% 12%,#8db8ec 0,rgba(141,184,236,0) 70%),radial-gradient(700px 520px at 92% 8%,#b6d4f5 0,rgba(182,212,245,0) 70%),radial-gradient(620px 520px at 85% 100%,#7fb0e6 0,rgba(127,176,230,0) 70%),linear-gradient(160deg,#9cc3ee 0%,#7fb0e6 55%,#a8cdf2 100%);box-shadow:0 14px 34px #0d2b4026}
.dhr-k{display:flex;align-items:center;gap:6px;font-size:12.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#fff}
.dhr-k i{width:9px;height:9px;border-radius:50%;display:inline-block}
.dhr-k i:nth-child(1){background:#ec6f9b}.dhr-k i:nth-child(2){background:#f2a93b}.dhr-k i:nth-child(3){background:#f2cf2a}.dhr-k i:nth-child(4){background:#9cc443;margin-right:6px}
.dhr h2{color:#fff;font-size:clamp(30px,4vw,44px);line-height:1.1;font-weight:800;letter-spacing:-.02em;margin:12px 0 8px}
.dhr h2 mark{white-space:nowrap;background:linear-gradient(transparent 58%,#fde38a 58%,#fde38a 92%,transparent 92%);color:#2a1f4a;padding:0 .06em;border-radius:2px}
.dhr-p{margin:0;font-size:16px;font-weight:600;color:#f4f8fd}
.dhr-soc{display:flex;gap:10px;margin-top:16px;flex-wrap:wrap}
.dhr-soc a{background:#fff;color:#2a1f4a;border-radius:999px;padding:9px 18px;font-weight:800;text-decoration:none;font-size:14.5px;box-shadow:0 6px 14px rgba(40,20,80,.15);transition:transform .15s}
.dhr-soc a:hover{transform:translateY(-1px)}
.dhr-bh{margin:24px 0 10px;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff}
.dhr-books{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.dhr-bk{display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.62);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.7);border-radius:18px;padding:10px 12px;text-decoration:none;color:#2a1f4a;min-width:0;transition:background .15s,transform .15s}
.dhr-bk:hover{background:rgba(255,255,255,.88);transform:translateY(-1px)}
button.dhr-bk{font:inherit;cursor:pointer;text-align:left}
#dPdf{position:fixed;inset:0;z-index:2147483100;background:rgba(15,23,42,.6);display:none;align-items:center;justify-content:center;padding:14px}
#dPdf.on{display:flex}
#dPdf .box{width:min(980px,100%);height:min(92vh,100%);background:#fff;border-radius:20px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 24px 60px rgba(0,0,0,.35)}
#dPdf .bar{display:flex;align-items:center;gap:10px;padding:10px 14px;background:linear-gradient(160deg,#9cc3ee,#7fb0e6 55%,#a8cdf2);color:#2a1f4a}
#dPdf .bar b{flex:1;font-size:16px;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#dPdf .bar a{background:#fff;color:#2a1f4a;border-radius:999px;padding:6px 12px;font-weight:800;font-size:13px;text-decoration:none;white-space:nowrap}
#dPdf .bar button{border:0;background:#2a1f4a;color:#fff;border-radius:999px;width:34px;height:34px;font-size:18px;cursor:pointer;flex:none}
#dPdf iframe{flex:1;width:100%;border:0;background:#f2f5f7}
#dPdf .fb{padding:10px 14px;font-size:13px;color:#5a6873;text-align:center}
@media(max-width:760px){#dPdf{padding:0}#dPdf .box{height:100%;border-radius:0}#dPdf .bar a{display:none}}
.dhr-bk img{width:46px;height:64px;object-fit:cover;border-radius:6px;box-shadow:0 4px 10px rgba(40,20,80,.22);flex:none}
.dhr-bk b{display:block;font-size:15px}.dhr-bk small{display:block;font-size:12px;color:#4a4370;margin-top:2px;line-height:1.35}
/* 2026-12-11: dấu hiệu bấm được — nút tròn ›, sách rung nhẹ và viền sáng lặp lại */
.dhr-bk{position:relative;overflow:visible;box-shadow:0 6px 16px rgba(40,20,80,.12)}
.dhr-bk span{flex:1;min-width:0}
.dhr-bk::after{content:"›";flex:none;width:30px;height:30px;border-radius:50%;background:#c42f66;color:#fff;font-size:22px;line-height:28px;text-align:center;font-weight:800;box-shadow:0 4px 10px rgba(196,47,102,.35);margin-left:auto;animation:dhrNudge 2.4s ease-in-out infinite}
.dhr-bk:nth-child(2)::after{animation-delay:.3s}.dhr-bk:nth-child(3)::after{animation-delay:.6s}
.dhr-bk img{animation:dhrGlow 2.4s ease-in-out infinite}
.dhr-bk:nth-child(2) img{animation-delay:.3s}.dhr-bk:nth-child(3) img{animation-delay:.6s}
@keyframes dhrNudge{0%,70%,100%{transform:translateX(0)}80%{transform:translateX(4px)}90%{transform:translateX(0)}}
@keyframes dhrGlow{0%,70%,100%{box-shadow:0 4px 10px rgba(40,20,80,.22)}80%{box-shadow:0 0 0 4px rgba(255,255,255,.9),0 0 0 7px rgba(196,47,102,.55)}}
@media(max-width:760px){.dhr-bk::after{width:24px;height:24px;font-size:18px;line-height:22px}}
@media(prefers-reduced-motion:reduce){.dhr-bk::after,.dhr-bk img{animation:none}}
.exgh{display:flex;align-items:center;gap:9px;font-size:1.1rem;font-weight:800;color:#2a1f4a;margin:26px 0 12px}
.exgh::before{content:"";width:10px;height:10px;border-radius:50%;background:linear-gradient(135deg,#7fb0e6,#0d5a8c);flex:none}
.exg.free .num{background:linear-gradient(135deg,#7fb0e6,#0d5a8c);box-shadow:0 6px 14px #0d5a8c40}
.exg.free .fr-ln .num{background:linear-gradient(135deg,#5cc3b0,#1f7a8c);box-shadow:0 6px 14px #1f7a8c40}
.exg.free .fr-rv .num{background:linear-gradient(135deg,#f7b3cc,#c42f66);box-shadow:0 6px 14px #c42f6640}
.exg.free .exb{border-radius:20px!important;padding:18px 8px 14px!important}
.exg.free .exb:hover{border-color:#7fb0e6!important;box-shadow:0 12px 26px #0d5a8c26!important}
.exg.free .exb{background:linear-gradient(180deg,#ffffff 0%,#f3f8fd 100%)!important;transition:transform .2s,box-shadow .2s,border-color .2s}
.exg.free .exb .num{width:68px;height:68px;border-radius:50%!important;box-shadow:0 0 0 7px #e5eff6,0 10px 20px #0d5a8c38!important;transition:transform .2s}
.exg.free .exb:hover .num{transform:scale(1.06)}
.exg.free .exb:hover{transform:translateY(-3px)}
.exg.free .fr-ln .num{box-shadow:0 0 0 7px #dff3ef,0 10px 20px #1f7a8c38!important}
.exg.free .fr-rv .num{box-shadow:0 0 0 7px #fbe6ee,0 10px 20px #c42f6638!important}
.exg.free .fl{font-size:13.5px;color:#2a1f4a;background:#eef5fb;border-radius:999px;padding:5px 12px;margin-top:2px;transition:background .2s,color .2s}
.exg.free .exb:hover .fl{background:#0d5a8c;color:#fff}
.drvi{border:0;border-radius:20px;box-shadow:0 10px 26px #0d2b4018}
.drvp i{background:#0d5a8cd9}
.drvi small{background:#e5eff6;color:#0d5a8c}
.dad{background:linear-gradient(160deg,#9cc3ee,#7fb0e6 55%,#a8cdf2);color:#2a1f4a;box-shadow:0 14px 34px #0d2b4026}
.dad a{background:#2a1f4a;color:#fff}
.dadt b{color:#2a1f4a}
.dhr-g{display:grid;grid-template-columns:minmax(0,1fr) 230px;gap:14px;align-items:end}
.dhr-l{align-self:start}
.dhr-t{display:flex;flex-direction:column;align-items:stretch;min-width:0}
.dhr-t{position:relative;padding-top:6px}
.dhr-tp{position:relative;align-self:center;height:165px;width:auto;max-width:100%;object-fit:contain;object-position:bottom;filter:drop-shadow(0 18px 22px rgba(30,15,60,.3));margin-bottom:-14px}
.dhr-tc{background:rgba(255,255,255,.62);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.7);border-radius:14px;padding:8px 11px;color:#2a1f4a}
.dhr-tc b{display:block;font-size:14px}.dhr-tc small{display:block;font-size:11px;color:#4a4370;margin-top:1px;line-height:1.3}
.dhr-tc ul{list-style:none;margin:5px 0 0;padding:0;display:grid;gap:2px}
.dhr-tc li{font-size:11px;font-weight:700;color:#2a1f4a;padding-left:10px;position:relative;line-height:1.3}
.dhr-tc li::before{content:"";position:absolute;left:0;top:5px;width:5px;height:5px;border-radius:50%;background:#c42f66}
@media(max-width:760px){.dhr-g{grid-template-columns:1fr}.dhr-t{flex-direction:column;align-items:stretch;margin-top:10px}.dhr-tp{height:130px;align-self:center;margin:0 0 -6px;flex:none}.dhr-tc{flex:none}.dhr-books{grid-template-columns:1fr}.dhr h2 mark{white-space:normal}}
/* 2026-12-11 (điện thoại): hero gọn — giáo viên và sách để song song, bớt chiều cao để tới đề thi/video sớm hơn */
@media(max-width:760px){.dhr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);column-gap:10px;row-gap:0;padding:18px 12px 14px;border-radius:22px;margin-bottom:16px}.dhr-g{display:contents}.dhr-l{grid-column:1/-1}.dhr h2{font-size:26px;margin:8px 0 4px}.dhr-p{display:none}.dhr-bk small{display:none}.dhr-bh{margin-bottom:8px}.dhr-soc{margin-top:10px;gap:6px}.dhr-soc a{padding:6px 12px;font-size:12.5px}.dhr-t{grid-column:1;grid-row:2/span 2;padding-top:0;justify-content:flex-end}.dhr-tp{height:112px;margin-bottom:-8px}.dhr-tc{padding:7px 8px;border-radius:12px}.dhr-tc b{font-size:12.5px;line-height:1.25}.dhr-tc small{font-size:10px}.dhr-tc li{font-size:10px}.dhr-bh{grid-column:2;grid-row:2;margin:4px 0 6px;font-size:11px}.dhr-books{grid-column:2;grid-row:3;grid-template-columns:1fr;gap:6px;align-content:start}.dhr-bk{padding:5px 7px;gap:8px;border-radius:12px}.dhr-bk img{width:30px;height:43px;border-radius:4px}.dhr-bk b{font-size:12.5px}.dhr-bk small{font-size:10px;margin-top:0}}
</style>"""
s = s.replace('app/media/brand/logo-ngang.svg', 'app/media/brand/logo-ngang.webp').replace('app/media/brand/logo-mark.svg', 'app/media/brand/logo-mark.webp')   # 2026-12-11: logo SVG không hiện trên worker → dùng WebP
s = s.replace('</head>', DESIGN_CSS + '</head>', 1)
s = s.replace('</head>', DHV_CSS + '</head>', 1)
s = s.replace('</body>', "<script>(()=>{const H=" + json.dumps(DHV_HTML, ensure_ascii=False) + ";const AD=" + json.dumps(AD_HTML, ensure_ascii=False) + ";const SC=" + json.dumps(SACH_HTML, ensure_ascii=False) + ";const HR=" + json.dumps(HERO_HTML, ensure_ascii=False) + ";const EN=location.pathname==='/en'||location.pathname==='/en/'||location.pathname.endsWith('en.html');const put=()=>{const g=document.querySelector('#examList .exg');if(!g)return;if(!g.classList.contains('free')){g.classList.add('free');g.querySelectorAll('.exb').forEach(b=>{const l=b.getAttribute('aria-label')||'',n=(l.match(/\\d+/)||[''])[0],m=b.querySelector('.num');const E=/(^\\/en(\\/|$)|en\\.html$)/.test(location.pathname),t=/nghe|listening/i.test(l)?'ln':b.classList.contains('rv')?'rv':'mk';b.classList.add('fr-'+t);if(m)m.innerHTML=t==='rv'?'<b>語</b>':(t==='ln'?'<em>🎧</em>':'')+'<b>'+n+'</b>';const c=document.createElement('span');c.className='fl';c.textContent=E?(t==='rv'?'Vocab · Kanji':t==='ln'?'Listening '+n:'Test '+n):(t==='rv'?'Từ vựng · Hán tự':t==='ln'?'Đề nghe '+n:'Đề '+n);b.appendChild(c)})}const h=g.previousElementSibling&&/exgh/.test(g.previousElementSibling.className)?g.previousElementSibling:g;if(EN){if(!document.getElementById('dSach'))h.insertAdjacentHTML('beforebegin',SC)}else{if(!document.getElementById('dHero')){const L0=document.getElementById('examList');if(L0)L0.insertAdjacentHTML('beforebegin',HR)}}if(!document.getElementById('dhVid'))g.insertAdjacentHTML('afterend',H);const v=document.getElementById('dhVid');if(v&&!document.getElementById('dAd'))v.insertAdjacentHTML('afterend',AD)};"
              "const re=window.renderExams;if(typeof re==='function')window.renderExams=function(){const r=re.apply(this,arguments);put();return r};put()})()</script>\n</body>", 1)
s = s.replace('</body>', RL_JS + '</body>', 1)
PDF_JS = ("<div id=\"dPdf\"><div class=\"box\"><div class=\"bar\"><b id=\"dPdfT\">Sách PDF</b>"
          "<a id=\"dPdfO\" href=\"#\" target=\"_blank\" rel=\"noopener\">Mở tab mới</a><button type=\"button\" id=\"dPdfX\" aria-label=\"Đóng\">×</button></div>"
          "<iframe id=\"dPdfF\" title=\"Xem sách PDF\"></iframe>"
          "<div class=\"fb\">Nếu trang không hiện sách, bấm “Mở tab mới” ở trên.</div></div></div>"
          "<script>(()=>{const M=document.getElementById('dPdf'),F=document.getElementById('dPdfF');"
          "const close=()=>{M.classList.remove('on');F.src='about:blank'};"
          "document.getElementById('dPdfX').onclick=close;M.onclick=e=>{if(e.target===M)close()};"
          "document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});"
          "document.addEventListener('click',e=>{const b=e.target.closest('[data-pdf]');if(!b)return;e.preventDefault();"
          "const u=b.getAttribute('data-pdf');if(matchMedia('(max-width:760px)').matches||/iPad|iPhone|iPod|Android/.test(navigator.userAgent)){window.open(u,'_blank');return}document.getElementById('dPdfT').textContent=b.getAttribute('data-pt')||'Sách PDF';"
          "document.getElementById('dPdfO').href=u;F.src=u+'#view=FitH';M.classList.add('on')})})()</script>")
s = s.replace('</body>', PDF_JS + '</body>', 1)   # 23/11: khoá phần Đọc hiểu Đề 2, Đề 3
# 21/11: tab "Học Gino" — link bản dùng thử của 5 ngành (tên worker lấy theo check-runs: gino-khachsan-trial, gino-vesinhtoanha-trial, gino-cbtp-app/trial, gino-xaydung/trial, gino-butsuryu-app/trial)
GINO = [('Khách sạn', '宿泊', 'https://khachsan.anhtrongtokuteigino.com/trial/', '#0d7d4d', 'ks.jpg'),
        ('Vệ sinh toà nhà', 'ビルクリーニング', 'https://gino-vesinhtoanha-trial.tronganh8a.workers.dev/', '#0d5a8c', 'vstn.jpg'),
        ('Chế biến thực phẩm', '飲食料品製造業', 'https://gino-cbtp-app.tronganh8a.workers.dev/trial/', '#c26a00', 'cbtp.jpg'),
        ('Xây dựng', '建設 · 土木・建築・ライフライン', 'https://gino-xaydung.tronganh8a.workers.dev/trial/', '#5b5f66', 'xd.jpg'),
        ('Logistics · Kho vận', '物流倉庫', 'https://gino-butsuryu-app.tronganh8a.workers.dev/trial/', '#c42f66', 'logi.jpg')]
GM = 'app/media/gino/'   # bìa giáo trình (Xây dựng: logo JAC, Logistics: tranh bìa app — ngành mới chưa có sách) + ảnh giáo viên
GINO_CSS = """<style>
.gnl{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin-top:6px}
.gnc{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid #e3e9f0;border-left:6px solid var(--gc);border-radius:16px;padding:12px 14px;text-decoration:none;color:#0d2b40;box-shadow:0 4px 14px #0d2b400d}
.gnc img{width:72px;height:96px;object-fit:cover;border-radius:6px;box-shadow:0 3px 10px #0d2b4026;flex:none;background:#fff}
.gnc .tx{display:flex;flex-direction:column;gap:3px;min-width:0}
.gnc b{font-size:1.12rem}.gnc .jp{color:var(--muted);font-size:.9rem}.gnc span.d{color:var(--muted);font-size:.86rem}
.gnc i{font-style:normal;align-self:flex-start;margin-top:5px;background:var(--gc);color:#fff;font-weight:800;border-radius:10px;padding:6px 12px;font-size:.9rem}
.gnc:hover{transform:translateY(-1px);box-shadow:0 8px 20px #0d2b4018}
.gnp{color:var(--muted);margin:2px 0 4px;font-weight:600}
.gvc{display:grid;grid-template-columns:170px 1fr;gap:20px;align-items:start;background:#fff;border:1px solid #e3e9f0;border-radius:18px;padding:18px;margin-top:22px;box-shadow:0 4px 14px #0d2b400d}
.gvc>img{width:170px;height:227px;object-fit:cover;border-radius:14px}
.gvc h3{margin:0;font-size:1.25rem;color:#0d2b40}.gvc .ro{color:#c42f66;font-weight:800;margin:2px 0 10px}
.gvc ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}.gvc li b{display:block;color:#0d2b40}.gvc li span{color:var(--muted);font-size:.92rem}
.gvc .ct{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.gvc .ct a{border-radius:10px;padding:8px 13px;font-weight:800;text-decoration:none;color:#fff;background:#1877f2}.gvc .ct a.tt{background:#111}
@media(max-width:640px){.gvc{grid-template-columns:1fr}.gvc>img{width:150px;height:200px}}
</style>"""
GINO_NAV = ('<button class="nav" data-go="gino" type="button"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
            '<path d="M3 21h18M5 21V9l7-5 7 5v12"/><path d="M9 21v-6h6v6"/></svg>Học Gino<span class="jp">特定技能</span></button>')
GV = ('<div class="h2 exgh" style="margin-top:26px">Giáo viên</div><div class="gvc"><img src="' + GM + 'gv.jpg" alt="Anh Trọng">'
      '<div><h3>Vương Trọng Anh</h3><div class="ro">Trọng Anh sensei · Luyện thi Tokutei Gino &amp; JFT-Basic</div><ul>'
      '<li><b>Học bổng Chính phủ Nhật Bản (MEXT)</b><span>Du học tại Đại học Giáo dục Osaka (大阪教育大学), 10/2022 – 08/2023.</span></li>'
      '<li><b>Tốt nghiệp xuất sắc khoa tiếng Nhật, Đại học Hà Nội</b><span>4 lần liên tiếp nhận học bổng khuyến khích học tập.</span></li>'
      '<li><b>JLPT N1 · Boki 3 · IT Passport</b><span class="jp">日本語能力試験N1・簿記3級・ITパスポート</span></li>'
      '<li><b>Kinh nghiệm giảng dạy N5 – N2</b><span>Hiện dạy luyện thi Tokutei Gino và JFT-Basic.</span></li>'
      '<li><b>Tuyển dụng &amp; thủ tục hành chính tại Nhật</b><span>Làm nhân sự, hồ sơ tư cách lưu trú cho người lao động Việt Nam tại Osaka.</span></li>'
      f'</ul><div class="ct"><a href="{FB}" target="_blank" rel="noopener">Nhắn Facebook</a><a class="tt" href="{TT}" target="_blank" rel="noopener">TikTok @anhtrong.daygino</a></div></div></div>')
GINO_SCREEN = ('<section class="screen" id="gino"><div class="topbar"><h1>Học Gino<span class="jp">特定技能1号 · 評価試験</span></h1></div>'
               '<p class="gnp">Học thử miễn phí 5 ngành Tokutei Gino của Anh Trọng: bài học song ngữ Nhật – Việt, đề thi thử có giải thích. Bấm vào ngành để vào học thử, không cần đăng nhập.</p>'
               '<div class="gnl">' + ''.join(f'<a class="gnc" style="--gc:{c}" href="{u}" target="_blank" rel="noopener"><img src="{GM}{im}" alt="{n}" loading="lazy"><span class="tx"><b>{n}</b><span class="jp">{j}</span><span class="d">Bản dùng thử · bài học + đề thi thử</span><i>Vào học thử →</i></span></a>' for n, j, u, c, im in GINO) +
               '</div>' + GV + '</section>')
_nv = s.index('<button class="nav" data-go="n3"'); _nv = s.index('</button>', _nv) + len('</button>')
s = s[:_nv] + GINO_NAV + s[_nv:]
_sc = s.index('<section class="screen" id="n3">'); _sc = s.index('</section>', _sc) + len('</section>')
s = s[:_sc] + GINO_SCREEN + s[_sc:]
s = s.replace('</head>', GINO_CSS + '</head>', 1)
_n = 'Chọn <b>Luyện tập</b> để xem ngay sau từng câu, hoặc <b>Thi thử</b> rồi xem lại sau khi nộp bài.'; assert s.count(_n) == 1
s = s.replace(_n, 'Bấm vào đề là làm luôn: chọn đáp án câu nào là hiện ngay đáp án đúng và giải thích của câu đó.')
# 23/12: tab Tổng ôn đọc hiểu chỉ có ở bản chính → gỡ hẳn khỏi bản dùng thử (cả bản /en)
for _pat in (r'\s*<button class="nav" data-go="dochieu".*?</button>', r'<section class="screen" id="dochieu">.*?</section>\s*',
             r'<link rel="stylesheet" href="app/dochieu\.css[^"]*">\s*', r'<script src="app/dochieu\.js[^"]*"></script>\s*'):
    s, _k = re.subn(_pat, '', s, flags=re.S); assert _k == 1, _pat
assert 'dhRoot' not in s
open(D + 'index.html', 'w', encoding='utf-8').write(s)
print('demo: bài học', {k: len(v) for k, v in OL.items()}, '· đề', NEX, '/', len(E), '· ngữ pháp', {k: len(v) for k, v in OG.items()},
      '· từ vựng', {k: len(v) for k, v in OV.items()}, '(', sum(1 for w in W if not w.get('lock')), 'từ ) · tài liệu từ vựng', {k: len(v) for k, v in ODV.items()},
      '· chữ Hán (nhóm 20)', ODK, '· video', OVID, '· BTVN', len(OHW), '/', len(H), '· theo buổi học', len(OB), '/', len(items), '·', len(ALLOW), 'file được mở')

# 23/11: bản dùng thử TIẾNG ANH (chỉ Làm đề, 6 đề mở) → en.html + app/data/exams_en.js · link jft-dungthu…/en
import importlib.util
_sp = importlib.util.spec_from_file_location('build_en', A + 'en/build_en.py'); _en = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_en)
_en.run(s.replace(RL_JS, ''), D, P, FB, TT, PANEL, AD_HTML, DHV_HTML, E, strict=os.environ.get('EN_STRICT') == '1')

# Bản sao trong public/_demo: worker chính (worker.js) phục vụ thư mục này khi truy cập bằng tên miền jft-dungthu.*
DD2 = P + '_demo/'
if os.path.exists(DD2): shutil.rmtree(DD2)
shutil.copytree(D, DD2)
