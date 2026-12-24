// "Đề mới 1" (jft-n1): dựng lại bài đọc thành ảnh rõ nét, chữ lấy theo video "Đề 1.mp4" anh gửi 25/12/2026.
// Cần /tmp/n1/{house,fire,fam}.jpg (tranh cắt từ video). Chạy: cd /tmp/tk && node <repo>/src/jft/youtube/make_n1.js → /tmp/n1/out/img/n1_rN.jpg
const {chromium}=require('playwright'), fs=require('fs');
const b64=f=>'data:image/jpeg;base64,'+fs.readFileSync('/tmp/n1/'+f+'.jpg').toString('base64');
const R=s=>s.replace(/\{([^|}]+)\|([^}]+)\}/g,'<ruby>$1<rt>$2</rt></ruby>');
const css=`body{margin:0;background:#fff;font-family:'Noto Sans CJK JP',sans-serif;color:#222}
.box{width:600px;padding:22px 26px;border:2px solid #bbb;background:#fffdf7;font-size:20px;line-height:2}
p{margin:0;text-indent:1em}
h3{text-align:center;margin:0 0 8px;font-size:27px} .c{text-align:center}
.med{width:820px;font-size:14px;line-height:1.55;background:#fff}
.med table{border-collapse:collapse;width:100%} .med td,.med th{border:1.5px solid #222;padding:4px 7px;vertical-align:middle} .med th{font-size:15px}
.med .nm{font-size:17px;font-weight:700;display:block} .med .n{text-align:center;font-size:19px;font-weight:700;width:34px;height:26px;padding:0}
.med .h{text-align:center;font-weight:700;padding:1px 4px}
.pill{width:58px;height:34px;border:2px solid #555;border-radius:30px 30px 8px 8px;margin:auto;display:flex;align-items:center;justify-content:center;gap:14px;background:#fff3c8}
.pill i{width:9px;height:9px;border:2px solid #555;border-radius:50%}
.tab{width:36px;height:36px;border:2px solid #555;border-radius:50%;margin:auto;background:#fff}
.news{width:800px;font-size:16px;line-height:2.15;border:3px solid #e9b9c4;border-radius:14px;background:#fffdf9}
.cols{display:flex;gap:26px} .cols>div{flex:1;min-width:0} .q{color:#d8375f;font-weight:700} rt{font-size:.55em}
.note{width:560px;background:#fff;line-height:1.9;font-size:19px}
.frame{border:3px solid #d33;border-radius:26px;padding:10px 26px;margin:14px 0;font-weight:700}`;
const med=(no,pic,name,eff,asa,hiru,yu,neru,how,warn)=>`<tr><td class="c" rowspan="2">${no}</td><td rowspan="2" style="width:96px">${pic}<div class="c" style="font-size:12px;font-weight:700">${name}</div></td><td rowspan="2" style="width:200px"><span class="nm">${name}</span>${eff}</td><td class="n">${asa}</td><td class="n">${hiru}</td><td class="n">${yu}</td><td class="n">${neru}</td><td rowspan="2">${warn}</td></tr><tr><td colspan="4" style="padding:3px 6px;white-space:nowrap">${how}</td></tr>`;
const pill='<div class="pill"><i></i><i></i></div>';
const P={
r1:['',`<p>けさ、7時20分に大きい地震がありました。今、私は駅の前にいます。地震があったとき、駅のトイレにいました。こわくて、動くことができなかった。地震がおさまった後、外に出ました。駅のかいさつにある時計は7時20分で、とまっています。電車は動いていません。まわりにいる人はみんな心配そうです。駅の古いビルがたおれています。たおれていないビルも、ガラスが割れたり、かべにひびがあったりします。ビルの中を見ると、いろいろなものがこわれています。危ないので、入れません。今は、駅員さんがみんなを呼んで、広場であつまっています。</p>`],
r3:['',`<p>先週の日曜日、ちいきのこくさいセンターでパーティーがありました。午前は、世界の歌とおどりのステージがおこなわれました。ステージのあとは、おきゃくさんにおどりを教えてくれるコーナーがありました。外の広場では、いろいろな国の料理や、アクセサリー、服などが売られていました。午後には、スピーチ大会がありました。いろいろなテーマのスピーチがあって、とてもおもしろかったです。外国人はみんな日本語でスピーチをしていました。友だちのインドネシア人のクマラさんは、日本での面白かったけいけんについて話していました。スピーチの後、「はじめてだったけれど、思ったより うまく話せたし、みんながわらってくれてよかった」と言っていました。</p>`],
r5:['med',`<div style="display:flex;justify-content:space-between;align-items:flex-end;font-size:19px;margin-bottom:8px"><div><b style="font-size:24px;border-bottom:2px solid #222">〇〇　〇〇　様</b> のお薬の説明書です。</div><div style="font-size:16px">令和〇年1月17日</div></div>
<table><tr><th rowspan="2">No</th><th rowspan="2">写真</th><th rowspan="2">薬の名前と効能</th><th colspan="4">用法・用量</th><th rowspan="2">注意事項</th></tr><tr><td class="h">朝</td><td class="h">昼</td><td class="h">夕</td><td class="h">寝前</td></tr>
${med(1,pill,'コーセン','病原菌を抑え、炎症や感染などの症状を治したり、予防したりするお薬です。','','','2','','1日1回　夕食後<br>1回2錠　<b>5日分</b>','吐き気、下痢、関節痛などが現れることがあります。')}
${med(2,'<div class="tab" style="background:#f6e94a"></div>','セキナクナール','咳を抑え、痰を出しやすくするお薬です。','1','1','1','','1日3回　毎食後<br>1回1錠　<b>5日分</b>','眠気やめまいを起こすことがありますので、車の運転や危険な作業は避けてください。')}
${med(3,'<div class="tab"></div>','イトトノエ','胃の粘膜を保護し、潰瘍を防止するお薬です。','1','','1','','1日2回　朝/夕食後<br>1回1錠　<b>5日分</b>','持病のある人や、服用中の薬のある人は、本剤を使う前に必ず医師と薬剤師に相談してください。')}
${med(4,pill.replace('class="pill"','class="pill" style="background:#cfeaf7"'),'ヒロゲック','気管支の収縮を抑制し、気管支喘息の症状を起こりにくくするお薬です。','','','','1','1日1回　寝る前<br>1回1錠　<b>5日分</b>','以前に薬を使用して、かゆみ、発疹などのアレルギー症状が出たことがある人、妊娠中または授乳中の人は、本剤を使う前に必ず医師と薬剤師に相談してください。')}</table>`],
r7:['news',R(`<div style="font-size:24px;font-weight:700;border-bottom:2px dashed #e9b9c4;margin-bottom:8px"><span class="q" style="font-size:17px">シリーズ No.86</span>　「{町|まち}のおとなりさん」　<span style="font-size:19px">モウ・モウ・アウンさん（ミャンマー）</span></div><div class="cols"><div>
<div class="q">―まず、はじめに{簡単|かんたん}に{自己紹介|じこしょうかい}をお{願|ねが}いします。</div>ミャンマーのヤンゴンから{来|き}たモウ・モウ・アウンと{申|もう}します。<br>{先月|せんげつ}、{日本|にほん}に{来|き}たばかりです。{介護|かいご}の{仕事|しごと}をしています。
<div class="q">―ヤンゴンはどんなところですか？</div>ミャンマーでいちばん{大|おお}きい{町|まち}です。「シュエダゴン・パゴダ」という{金色|きんいろ}のパゴダが{有名|ゆうめい}です。{古|ふる}い{町|まち}ですけど、{最近|さいきん}は、{高|たか}いビルが{増|ふ}えています。
<div class="q">―{日本|にほん}はどうですか？</div>{食|た}べ{物|もの}がとてもおいしいです。
<div class="q">―{日本|にほん}に{来|き}て、{驚|おどろ}いたことがありますか？</div>うーん、{町|まち}が{夜|よる}とても{明|あか}るくて、びっくりしました。</div><div>
<div class="q">―{日本語|にほんご}は、どこで{勉強|べんきょう}しましたか？</div>{日本|にほん}に{来|く}る{前|まえ}に、ヤンゴンで1{年|ねん}{勉強|べんきょう}しました。{今|いま}は、{週|しゅう}に2{回|かい}、{交流協会|こうりゅうきょうかい}のクラスで{勉強|べんきょう}しています。
<div class="q">―{好|す}きなことは{何|なん}ですか？</div>{歩|ある}くことです。{自然|しぜん}が{大好|だいす}きで、ミャンマーでは、ときどき、{友|とも}だちとキャンプをしたり、ハイキングをしたりしました。
<div class="q">―{日本|にほん}では、どんなことがしたいですか？</div>まず、{仕事|しごと}をはやく{覚|おぼ}えたいです。それから、たくさん、{友|とも}だちを{作|つく}りたいです。{休|やす}みの{日|ひ}は、いろいろなところへ{行|い}って、{日本|にほん}のことを{知|し}りたいです。できれば、{富士山|ふじさん}に{登|のぼ}ってみたいですね。
<div class="q" style="text-align:right">{明|あか}るくて{元気|げんき}なモウさん、これからもがんばって{下|くだ}さい。</div></div></div>`)],
r9:['note',`<h3 style="font-size:32px"><span style="color:#d22;font-size:46px">断水</span>のお知らせ</h3><div class="c" style="font-size:17px">水道工事のため、下記のとおり断水いたします。</div><div class="frame"><div class="c">記</div>日にち　4月9日（木）<br>時　間　午後2時30分～4時30分</div><b>断水後、水を使うときは、にごることがありますので、しばらく水を出してから使用してください。</b><div style="margin-top:12px;font-size:17px">ご迷惑をおかけしますが、ご協力お願いいたします。</div><div style="text-align:right;margin-top:16px;font-size:16px">やはら水道営業所／TEL 012-345-678</div>`],
r10:['note',`<h3 style="font-size:32px;margin-bottom:14px">防災訓練のお知らせ</h3>●3月10日（日）10時から<br>●さくら小学校校庭<br>　　（雨天の場合：体育館）<br><span style="font-size:16px">【訓練内容】<br>　通報訓練・避難訓練・消火訓練・AED訓練など</span><div style="display:flex;justify-content:center;gap:50px;margin:10px 0"><img src="${b64('house')}" height="110"><img src="${b64('fire')}" height="120"></div><div style="display:flex;align-items:center;gap:14px"><div style="border:2px solid #444;border-radius:18px;padding:8px 16px;font-size:17px">みなさん、<br>隣近所の人と声をかけあって<br>できるだけ参加しましょう。</div><img src="${b64('fam')}" height="150"></div><div style="text-align:right;font-size:16px">さくら町自治会</div>`]};
(async()=>{const br=await chromium.launch();const p=await br.newPage({deviceScaleFactor:1.6,viewport:{width:1000,height:900}});
for(const k in P){const [cls,h]=P[k];fs.writeFileSync('/tmp/n1/_p.html',`<!doctype html><meta charset="utf-8"><style>${css}</style><div class="box ${cls}">${h}</div>`);
 await p.goto('file:///tmp/n1/_p.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 await (await p.$('.box')).screenshot({path:`/tmp/n1/out/img/n1_${k}.jpg`,type:'jpeg',quality:88});}
await br.close()})();
