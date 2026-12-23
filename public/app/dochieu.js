/* Tab "Tổng ôn đọc hiểu" – chọn đáp án là chấm ngay, hiện giải thích. Dữ liệu: app/data/dochieu.js (dựng bằng src/dochieu/build.py) */
(function(){
'use strict';
var root=document.getElementById('dhRoot'); if(!root)return;
var D=null, ALL=[], cur=1, filter='all', loading=false, wrap=null;
var user=(document.cookie.match(/(?:^|; )jft_user=([^;]*)/)||[0,''])[1];
var KEY='jftDH_'+user, S={};
try{S=JSON.parse(localStorage.getItem(KEY))||{}}catch(e){}
/* bản dịch: chưa bấm nút thì chỉ hiện sau khi đã trả lời */
var vpref=null;
try{var v0=localStorage.getItem(KEY+'_vi');if(v0!==null)vpref=v0==='1'}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
var ABC=['A','B','C','D','E'];
function $(s){return root.querySelector(s)}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
/* 「…」 tô vàng, ①②③ → A B C cho khớp nút chọn */
function mark(s){return esc(s).replace(/「([^」]*)」/g,'<span class="dh-q">「$1」</span>')}
function abc(s){return s.replace(/[①②③④]/g,function(c){return '<b class="dh-k">'+ABC['①②③④'.indexOf(c)]+'</b>'})}
function done(q){return S[q.n]!==undefined}
function ok(q){return S[q.n]===q.a}
function list(){return ALL.filter(function(q){return filter==='all'?true:filter==='sai'?(done(q)&&!ok(q))||q.n===cur:q.de===+filter})}

window.dhOpen=function(){
  if(D||loading)return; loading=true; root.innerHTML='<p class="dh-load">Đang tải bài đọc…</p>';
  var sc=document.createElement('script'); sc.src=root.getAttribute('data-src');
  sc.onload=function(){D=window.DOCHIEU; D.sets.forEach(function(st){st.qs.forEach(function(q){q.de=st.de;ALL.push(q)})});
    try{var c=+localStorage.getItem(KEY+'_c');if(c>0&&c<=ALL.length)cur=c}catch(e){}
    filter=String(ALL[cur-1].de); shell(); draw()};
  sc.onerror=function(){loading=false;sc.remove();root.innerHTML='<p class="dh-load">Không tải được. Anh/chị bấm lại tab này hoặc tải lại trang.</p>'};
  document.head.appendChild(sc);
};

function shell(){
  root.innerHTML='<div class="dh-head"><div class="dh-sum" id="dhSum"></div></div>'
  +'<details class="dh-tips"><summary>Cách làm bài đọc hiểu</summary><div>'+D.tips.map(function(t,i){return '<p><i>'+(i+1)+'</i><b>'+esc(t[0])+'</b><span>'+esc(t[1])+'</span></p>'}).join('')+'</div></details>'
  +'<div class="dh-sets" id="dhSets"></div><div class="dh-nums" id="dhNums"></div><div id="dhBody"></div>';
  wrap=root;
}
function chips(){
  var wrong=ALL.filter(function(q){return done(q)&&!ok(q)}).length;
  var h=D.sets.map(function(st){var d=st.qs.filter(done).length;
    return '<button type="button" data-f="'+st.de+'" class="'+(filter===String(st.de)?'on':'')+(d===st.qs.length?' full':'')+'"><b>Đề '+st.de+'</b><small>'+d+'/'+st.qs.length+'</small></button>'}).join('');
  h+='<button type="button" data-f="all" class="'+(filter==='all'?'on':'')+'"><b>Tất cả</b><small>'+ALL.length+' câu</small></button>';
  h+='<button type="button" data-f="sai" class="red '+(filter==='sai'?'on':'')+'"'+(wrong?'':' disabled')+'><b>Câu làm sai</b><small>'+wrong+' câu</small></button>';
  $('#dhSets').innerHTML=h;
  var n=ALL.filter(done).length, r=ALL.filter(function(q){return ok(q)}).length;
  $('#dhSum').innerHTML='<span>Đã làm <b>'+n+'</b>/'+ALL.length+'</span><span class="g">Đúng <b>'+r+'</b></span><span class="r">Sai <b>'+(n-r)+'</b></span><i class="bar"><i style="width:'+(n/ALL.length*100)+'%"></i></i>';
}
function nums(){
  $('#dhNums').innerHTML=list().map(function(q){var c=(q.n===cur?'on ':'')+(done(q)?(ok(q)?'ok':'no'):'');
    return '<button type="button" data-n="'+q.n+'" class="'+c+'" aria-label="Câu '+q.n+'">'+q.n+'</button>'}).join('');
}
function img(s){return '<button type="button" class="dh-img" data-zoom="'+s+'" aria-label="Phóng to ảnh"><img src="'+s+'" alt="Bài đọc"></button>'}
function explain(q){
  var right=ok(q);
  var h='<div class="dh-ex"><div class="dh-verdict '+(right?'ok':'no')+'"><i>'+(right?'✓':'✕')+'</i><div><small>'+(right?'Chính xác':'Chưa đúng')+'</small><b>Đáp án đúng: '+(q.pics.length?'tranh '+ABC[q.a]:ABC[q.a]+'. <span class="jp">'+q.o[q.a]+'</span>')+'</b></div></div>';
  h+='<section><h4>Vì sao chọn '+ABC[q.a]+'</h4>'+q.gt.map(function(p){return '<p>'+abc(mark(p))+'</p>'}).join('')+'</section>';
  h+='<section><h4>Cách đọc bài này</h4><p>'+abc(mark(q.dh))+'</p></section>';
  if(q.tv.length)h+='<section><h4>Từ vựng trong bài</h4><ul class="dh-tv">'+q.tv.map(function(r){return '<li><span class="w jp">'+r[0]+'</span><span class="m">'+esc(r[2])+(r[1]?'<small>'+esc(r[1])+'</small>':'')+'</span></li>'}).join('')+'</ul></section>';
  if(q.ct.length)h+='<section><h4>Cấu trúc cần nhớ</h4>'+q.ct.map(function(c){return '<div class="dh-ct"><b>'+esc(c[0])+'</b><span class="jp">'+esc(c[1])+'</span>'+(c[2]?'<small>'+esc(c[2])+'</small>':'')+'</div>'}).join('')+'</section>';
  return h+'</div>';
}
function draw(){
  var q=ALL[cur-1], L=list(), i=L.indexOf(q), d=done(q);
  try{localStorage.setItem(KEY+'_c',cur)}catch(e){}
  chips(); nums();
  var vi=vpref===null?d:vpref;
  var opts=q.o.map(function(o,k){var c='';if(d){if(k===q.a)c='ok';else if(k===S[q.n])c='no';else c='dim'}
    return '<button type="button" class="dh-o '+c+(q.pics.length?' pic':'')+'" data-o="'+k+'"'+(d?' aria-disabled="true"':'')+'><i>'+ABC[k]+'</i>'
      +(q.pics.length?'<img src="'+q.pics[k]+'" alt="Tranh '+ABC[k]+'">':'<span><span class="jp">'+o+'</span>'+(vi&&q.vo[k]!==o?'<span class="dh-vi">'+esc(q.vo[k])+'</span>':'')+'</span>')
      +(d&&k===q.a?'<em>✓</em>':d&&k===S[q.n]?'<em>✕</em>':'')+'</button>'}).join('');
  var read=q.imgs.map(img).join('')+(q.body?'<div class="dh-text jp">'+q.body+'</div>':'');
  if(vi&&read)read+='<div class="dh-trans"><b>Bản dịch bài đọc</b>'+esc(q.vp)+'</div>';
  $('#dhBody').innerHTML='<article class="dh-card'+(read?'':' solo')+(vi?' vi':'')+'">'
    +'<header><span class="dh-no">Câu '+q.n+'</span><span class="dh-de">Đề '+q.de+'</span>'
    +'<button type="button" class="dh-vib'+(vi?' on':'')+'" data-vi="1" aria-pressed="'+vi+'">Dịch tiếng Việt</button></header>'
    +'<h3 class="jp">'+q.q+'</h3>'+(vi?'<p class="dh-vq">'+esc(q.vq)+'</p>':'')
    +'<div class="dh-cols">'+(read?'<div class="dh-read">'+read+'</div>':'')
    +'<div class="dh-do"><div class="dh-opts'+(q.pics.length?' pics':'')+'">'+opts+'</div>'
    +(d?explain(q):'<p class="dh-hint">Chọn một đáp án để xem giải thích.</p>')
    +'</div></div></article>'
    +'<div class="dh-nav"><button type="button" data-go-q="-1"'+(i<=0?' disabled':'')+'>← Câu trước</button>'
    +(d?'<button type="button" class="redo" data-redo="1">Làm lại câu này</button>':'<span></span>')
    +'<button type="button" class="pri" data-go-q="1"'+(i>=L.length-1?' disabled':'')+'>Câu tiếp →</button></div>'
    +(filter!=='all'&&filter!=='sai'&&L.some(done)?'<button type="button" class="dh-reset" data-reset="1">Xoá kết quả Đề '+filter+' để làm lại</button>':'');
  var on=root.querySelector('.dh-nums .on'); if(on){var p=on.parentNode;p.scrollLeft=on.offsetLeft-p.offsetLeft-p.clientWidth/2+on.clientWidth/2}
}
function top_(){var y=$('#dhBody').getBoundingClientRect().top+window.pageYOffset-70;if(window.pageYOffset>y)window.scrollTo(0,y)}
function goQ(step){var L=list(),i=L.indexOf(ALL[cur-1])+step;if(i<0||i>=L.length)return;cur=L[i].n;draw();top_()}
function pick(k){var q=ALL[cur-1];if(done(q)||k>=q.o.length)return;S[q.n]=k;save();draw()}
function zoom(src){var z=document.createElement('div');z.className='dh-zoom';z.innerHTML='<img src="'+src+'" alt="Bài đọc phóng to"><button type="button" aria-label="Đóng">×</button>';
  z.onclick=function(e){if(e.target.tagName==='IMG')z.classList.toggle('big');else z.remove()};document.body.appendChild(z)}
var armed=null;
root.addEventListener('click',function(e){
  if(!D)return; var t;
  if((t=e.target.closest('[data-f]'))){filter=t.getAttribute('data-f');
    var L=filter==='all'?ALL:filter==='sai'?ALL.filter(function(q){return done(q)&&!ok(q)}):ALL.filter(function(q){return q.de===+filter});
    if(!L.length)return; var todo=L.filter(function(q){return !done(q)})[0];
    if(L.indexOf(ALL[cur-1])<0||filter==='sai')cur=(filter==='sai'?L[0]:todo||L[0]).n; draw();return}
  if((t=e.target.closest('[data-n]'))){cur=+t.getAttribute('data-n');draw();return}
  if((t=e.target.closest('[data-o]'))){pick(+t.getAttribute('data-o'));return}
  if((t=e.target.closest('[data-go-q]'))){goQ(+t.getAttribute('data-go-q'));return}
  if((t=e.target.closest('[data-vi]'))){vpref=t.getAttribute('aria-pressed')!=='true';try{localStorage.setItem(KEY+'_vi',vpref?'1':'0')}catch(err){}draw();return}
  if(e.target.closest('[data-redo]')){delete S[cur];save();draw();return}
  if((t=e.target.closest('[data-reset]'))){
    if(armed!==filter){armed=filter;t.textContent='Bấm lần nữa để xoá kết quả Đề '+filter;return}
    armed=null;ALL.forEach(function(q){if(q.de===+filter)delete S[q.n]});save();cur=ALL.filter(function(q){return q.de===+filter})[0].n;draw();top_();return}
  if((t=e.target.closest('[data-zoom]')))zoom(t.getAttribute('data-zoom'));
});
document.addEventListener('keydown',function(e){
  var z=document.querySelector('.dh-zoom'); if(z){if(e.key==='Escape')z.remove();return}
  if(!D||!document.getElementById('dochieu').classList.contains('on')||e.ctrlKey||e.metaKey||e.altKey)return;
  if(/INPUT|TEXTAREA|SELECT/.test((e.target.tagName||''))||e.target.isContentEditable||document.querySelector('.cbt.on'))return;
  if(e.key==='ArrowRight')goQ(1); else if(e.key==='ArrowLeft')goQ(-1);
  else if(/^[1-4]$/.test(e.key))pick(+e.key-1);
});
})();
