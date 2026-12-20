<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>VAPE HUB</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
:root{--bg:#070b1c;--card:rgba(14,20,46,.82);--line:rgba(120,150,255,.22);--a:#3fc8ff;--b:#a45cff;--t:#eaf0ff;--m:#8d9bc7}
*{box-sizing:border-box;margin:0;-webkit-tap-highlight-color:transparent}
body{font:15px/1.4 system-ui,sans-serif;color:var(--t);background:var(--bg) url(bg.jpg) center/cover fixed;min-height:100vh;padding:0 0 84px}
body:before{content:"";position:fixed;inset:0;background:rgba(5,8,22,.72);z-index:-1}
#snow{position:fixed;inset:0;pointer-events:none;z-index:50}
#gl{position:fixed;top:0;left:0;right:0;height:34px;z-index:40;pointer-events:none;display:flex;justify-content:space-around;
 border-bottom:2px solid #2a3560;border-radius:0 0 50% 50%/0 0 22px 22px}
#gl i{width:9px;height:13px;border-radius:50% 50% 45% 45%;margin-top:14px;animation:tw 1.8s infinite alternate}
@keyframes tw{from{opacity:.35;box-shadow:0 0 2px currentColor}to{opacity:1;box-shadow:0 0 12px 4px currentColor}}
#v{padding:44px 14px 0}
h2{font-size:20px;margin:16px 0 10px}
.c{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;margin-bottom:10px;backdrop-filter:blur(6px)}
.hero{text-align:center;padding-top:6px}.hero img{width:96px;height:96px;border-radius:24px;box-shadow:0 0 28px var(--b)}
.hero h1{font-size:30px;letter-spacing:1px;background:linear-gradient(90deg,var(--a),var(--b));-webkit-background-clip:text;color:transparent;margin-top:8px}
.hero p{color:var(--m)}
.row{display:flex;gap:8px}.row>*{flex:1}
button,.btn{font:inherit;color:#fff;border:0;border-radius:12px;padding:11px 14px;background:linear-gradient(90deg,#2a8bff,var(--b));cursor:pointer;text-align:center}
.g{background:rgba(120,150,255,.14);border:1px solid var(--line)}
input,select,textarea{width:100%;font:inherit;color:var(--t);background:rgba(8,12,30,.8);border:1px solid var(--line);border-radius:12px;padding:11px;margin-bottom:8px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.p img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:12px;background:#10163a}
.p b{display:block;margin:6px 0 2px}.p small{color:var(--m)}
.chips{display:flex;gap:8px;overflow-x:auto;margin:8px 0}.chips button{white-space:nowrap;padding:8px 14px}
nav{position:fixed;bottom:0;left:0;right:0;display:flex;background:rgba(7,11,28,.94);border-top:1px solid var(--line);padding:6px 0 calc(6px + env(safe-area-inset-bottom));z-index:45}
nav a{flex:1;text-align:center;font-size:12px;color:#c9d2ee;display:flex;flex-direction:column;align-items:center;gap:2px}
nav a i{width:60px;height:34px;border-radius:17px;display:flex;align-items:center;justify-content:center;position:relative}
nav a.on{color:#ffe7a3}nav a.on i{background:rgba(255,231,163,.16);box-shadow:0 0 16px rgba(255,214,120,.22)}
nav svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}nav a.on svg{fill:currentColor}
nav b{position:absolute;top:-2px;right:8px;background:#ff4d6d;color:#fff;font-size:10px;border-radius:9px;padding:0 5px}
.gv{border-color:var(--b);box-shadow:0 0 18px rgba(164,92,255,.25)}
.av{width:64px;height:64px;border-radius:50%;object-fit:cover;border:2px solid var(--a)}
.m{position:fixed;inset:0;background:rgba(3,5,14,.8);z-index:60;overflow:auto;padding:30px 14px}
.q{display:flex;align-items:center;gap:8px;justify-content:space-between}.q button{padding:4px 12px}

.srch{display:flex;align-items:center;gap:10px;border:1.5px solid rgba(200,180,120,.45);border-radius:22px;background:rgba(14,20,44,.9);padding:0 16px;margin-bottom:12px}
.srch input{border:0;background:none;margin:0;padding:15px 0}.srch svg{width:24px;height:24px;stroke:#c9d2ee;fill:none;stroke-width:2;flex:none}
.catp{position:relative;background:rgba(14,20,44,.9);border-radius:20px;padding:2px 8px 8px}
.catp .chips{margin:0;gap:6px;padding-top:10px}.ct small{display:inline-block}.catp .chev{position:absolute;right:4px;top:40px;font-size:28px;background:rgba(14,20,44,.95);padding:0 3px}
.ct{min-width:86px;text-align:center;cursor:pointer;color:#c9d2ee}
.ti{position:relative;width:72px;height:72px;margin:0 auto 6px;border-radius:22px;background:#2a3250;display:flex;align-items:center;justify-content:center}
.ti svg{width:34px;height:34px;fill:none;stroke:#eef2ff;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.ti em{position:absolute;top:-6px;right:-4px;font:700 11px system-ui;background:#3a4262;color:#dfe5ff;border-radius:10px;padding:2px 8px}
.ct.on .ti{background:linear-gradient(135deg,#ffa59d,#f28a8a)}.ct.on .ti svg{stroke:#8a3a40}
.ct.on small{color:#ff9d97;font-weight:600;border-bottom:2px solid #ff9d97;padding-bottom:3px}
.of{background:rgba(14,20,44,.9);border:1.5px solid rgba(160,175,220,.35);border-radius:16px;padding:14px;display:flex;align-items:center;justify-content:center;gap:8px}
.of.on{border-color:#ff9d97;color:#ffb3ad;box-shadow:0 0 12px rgba(255,157,151,.25)}.of svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}
.sh{position:fixed;left:0;right:0;bottom:0;background:#0f1630;border-radius:22px 22px 0 0;padding:16px;max-height:82vh;overflow:auto;border-top:1px solid var(--line)}
</style></head><body>
<canvas id="snow"></canvas><div id="gl"></div><div id="v"></div>
<nav id="nav"></nav><div id="modal"></div>
<script>
const T=Telegram.WebApp;T.ready();T.expand();
// === НАСТРОЙКА: адрес бота на Bothost (без https:// и без слэша) ===
const MGR='gumixizz',TECH='gumixizz'; // Менеджер и Тех отдел (ники без @)
const API_HOST='bot-1797559325-9024-vapehub.bothost.tech';
const BASE=location.hostname.endsWith('bothost.tech')?'':'https://'+API_HOST;
let S={},cart={},tab='home',cat='Все',qs='',P='';
const $=s=>document.querySelector(s);
const api=async(act,d={})=>{const r=await fetch(BASE+'/api',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({init:T.initData,act,...d})});return r.json()};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));let CS=[],SP=false,SO='pop',IN=false;
const IC={grid:'<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="7.5" height="7.5" rx="2.4"/><rect x="13" y="3.5" width="7.5" height="7.5" rx="2.4" fill="currentColor" opacity=".35"/><rect x="3.5" y="13" width="7.5" height="7.5" rx="2.4"/><rect x="13" y="13" width="7.5" height="7.5" rx="2.4"/></svg>',
pod:'<svg viewBox="0 0 24 24"><rect x="8" y="9" width="8" height="12" rx="2.5"/><path d="M10 9V6h4v3"/><rect x="10.5" y="14" width="3" height="4" rx="1"/><path d="M10 3.5c1-1 2 1 3 0"/></svg>',
drop:'<svg viewBox="0 0 24 24"><path d="M12 3c3.5 4.5 6.5 7.6 6.5 11.2a6.5 6.5 0 0 1-13 0C5.5 10.6 8.5 7.5 12 3z"/></svg>',
stick:'<svg viewBox="0 0 24 24"><g transform="rotate(45 12 12)"><rect x="8.5" y="1.5" width="7" height="21" rx="3.2"/><path d="M8.5 6.5h7"/></g></svg>',
gear:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M18.7 5.3l-2.1 2.1M7.4 16.6l-2.1 2.1"/><circle cx="12" cy="12" r="6.5"/></svg>',
box:'<svg viewBox="0 0 24 24"><path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/></svg>'};
const CATS=[['Все',IC.grid],['POD-системы',IC.pod,'TOP'],['Жидкости',IC.drop],['Одноразки',IC.stick,'HIT'],['Расходники',IC.gear]];
const SOS=['pop','asc','desc','alpha'],SOL={pop:'Популярные',asc:'Дешевле',desc:'Дороже',alpha:'По алфавиту'};
const pl=n=>n%10==1&&n%100!=11?'товар':[2,3,4].includes(n%10)&&![12,13,14].includes(n%100)?'товара':'товаров';
const rub=n=>n.toLocaleString('ru')+' ₽';
const img2url=f=>new Promise(r=>{const i=new Image();i.onload=()=>{const c=document.createElement('canvas'),k=Math.min(1,500/Math.max(i.width,i.height));c.width=i.width*k;c.height=i.height*k;c.getContext('2d').drawImage(i,0,0,c.width,c.height);r(c.toDataURL('image/jpeg',.75))};i.src=URL.createObjectURL(f)});
const pick=cb=>{const i=document.createElement('input');i.type='file';i.accept='image/*';i.onchange=async()=>cb(await img2url(i.files[0]));i.click()};
const pic=p=>esc(p.photo||'logo.jpg');
// гирлянда
$('#gl').innerHTML=Array.from({length:14},(_,i)=>{const c=['#ff4d6d','#3fc8ff','#ffd166','#a45cff','#5cff9d'][i%5];return`<i style="color:${c};background:${c};animation-delay:${(i*.27)%1.8}s"></i>`}).join('');
// снег
const cv=$('#snow'),cx=cv.getContext('2d');let W,H,F=[];
const rs=()=>{W=cv.width=innerWidth;H=cv.height=innerHeight};rs();addEventListener('resize',rs);
for(let i=0;i<70;i++)F.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.6+.8,s:Math.random()*.9+.4,d:Math.random()*6});
(function f(){cx.clearRect(0,0,W,H);cx.fillStyle='rgba(255,255,255,.85)';F.forEach(p=>{p.y+=p.s;p.d+=.01;p.x+=Math.sin(p.d)*.5;if(p.y>H){p.y=-5;p.x=Math.random()*W}cx.beginPath();cx.arc(p.x,p.y,p.r,0,7);cx.fill()});requestAnimationFrame(f)})();

const tg=u=>T.openTelegramLink(u);
const calc=it=>{const sub=it.reduce((a,[p,n])=>a+p.price*n,0),d=Math.floor(sub*S.levels[S.lv][2]/100),af=sub-d,sp=SP?Math.min(S.me.points,Math.floor(af*.15)):0;return{sub,d,sp,tot:af-sp}};
const fls=p=>{try{return JSON.parse(p.flavors||'[]')}catch(e){return[]}};
let SH=null,CK=[],HS=0,HT='in';
const rows=p=>{const F=fls(p);return F.length?F:[{n:'',s:p.stock}]};
const hist=()=>{const l=S.hist.filter(x=>HT=='all'||x.delta>0);return`<div class="row" style="margin:10px 0"><button class="${HT=='in'?'':'g'}" onclick="HT='in';render()">Начисления</button><button class="${HT=='all'?'':'g'}" onclick="HT='all';render()">Все операции</button></div>`+(l.length?l.map(x=>`<div class="q" style="padding:6px 0;border-top:1px solid var(--line)"><span>${esc(x.note)}<br><small style="color:var(--m)">${new Date(x.ts*1000).toLocaleString('ru',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})}</small></span><span style="text-align:right"><b style="color:${x.delta>0?'#3ddc84':'#ff5c6c'}">${x.delta>0?'+':''}${x.delta} Б</b><br><small>Баланс: ${x.bal} Б</small></span></div>`).join(''):'<small style="color:var(--m)">Пока пусто</small>')};
function openP(id){SH={id,q:{}};sheet()}
function closeP(){SH=null;$('#modal').innerHTML=''}
function shq(i,d){const p=S.products.find(x=>x.id==SH.id),f=rows(p)[i],c=Math.max(0,Math.min(f.s,(SH.q[f.n]||0)+d));c?SH.q[f.n]=c:delete SH.q[f.n];sheet()}
function toCart(){const p=S.products.find(x=>x.id==SH.id);Object.keys(SH.q).forEach(f=>{const k=p.id+'|'+f,mx=(rows(p).find(x=>x.n==f)||{s:0}).s;cart[k]=Math.min(mx,(cart[k]||0)+SH.q[f])});T.HapticFeedback.impactOccurred('light');closeP();nav()}
function sheet(){const p=S.products.find(x=>x.id==SH.id),R=rows(p),n=Object.values(SH.q).reduce((a,b)=>a+b,0);
 $('#modal').innerHTML=`<div class="m" style="padding:0" onclick="if(event.target==this)closeP()"><div class="sh"><div class="q"><div style="display:flex;gap:10px;align-items:center"><img src="${pic(p)}" style="width:54px;height:54px;border-radius:10px;object-fit:cover"><div><small style="color:var(--m)">${esc(p.cat)}</small><br><b>${esc(p.name)}</b><br><small>${rub(p.price)} / шт</small></div></div><button class="g" onclick="closeP()">✕</button></div>
 ${R.map((f,i)=>{const c=SH.q[f.n]||0;return`<div class="c q" style="margin:8px 0 0;${c?'border-color:#ff9d97':''}"><span>${esc(f.n||'Количество')}<br><small style="color:${f.s>0?'#f5a623':'var(--m)'}">${f.s>0?'⚡ Осталось: '+f.s+' шт.':'Нет в наличии'}</small></span>${c?`<span><button class="g" onclick="shq(${i},-1)">−</button> <b style="padding:0 8px">${c}</b> <button class="g" onclick="shq(${i},1)">+</button></span>`:`<button class="g" ${f.s>0?'':'disabled'} onclick="shq(${i},1)">+ Выбрать</button>`}</div>`}).join('')}
 <button style="width:100%;margin-top:12px;background:${n?'linear-gradient(90deg,#ff9d97,#f28a8a)':''};color:${n?'#3a1216':'#fff'}" ${n?'':'disabled'} onclick="toCart()">${n?`✓ В корзину (${n} шт) · ${rub(n*p.price)}`:'Выберите хотя бы 1 вкус'}</button></div></div>`}
function inc(i,d){const k=CK[i],p=S.products.find(x=>x.id==k.split('|')[0]),f=(rows(p).find(x=>x.n==k.split('|')[1])||{s:0}).s;cart[k]=Math.min(f,(cart[k]||0)+d);if(cart[k]<=0)delete cart[k];render()}
function clrFav(){$('#modal').innerHTML=`<div class="m" style="padding:0" onclick="if(event.target==this)closeP()"><div class="sh"><div class="q"><b style="font-size:20px">Очистить избранное?</b><button class="g" onclick="closeP()">✕</button></div><p style="color:var(--m);margin:8px 0 14px">Все сохранённые товары будут удалены из списка.</p><div class="row"><button class="g" onclick="closeP()">Отмена</button><button onclick="doClr()">Очистить</button></div></div></div>`}
async function doClr(){await api('fav_clear');S.favs=[];closeP();render()}
function favAll(){let n=0;S.products.filter(p=>S.favs.includes(p.id)).forEach(p=>{const f=rows(p).find(x=>x.s>0);if(f){const k=p.id+'|'+f.n;cart[k]=Math.min(f.s,(cart[k]||0)+1);n++}});nav();T.showAlert(n?'Добавлено в корзину: '+n:'Нет товаров в наличии')}
const NI={home:'<svg viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v9a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/></svg>',cat:IC.grid,
cart:'<svg viewBox="0 0 24 24"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
fav:'<svg viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.3a4.3 4.3 0 0 1 7.5 2.5C19.5 15.4 12 20 12 20z"/></svg>',
me:'<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0z"/></svg>'};
function nav(){const n=Object.values(cart).reduce((a,b)=>a+b,0),cur=['orders','adm','gv'].includes(tab)?'me':tab;
 $('#nav').innerHTML=[['home','Главная'],['cat','Каталог'],['cart','Корзина'],['fav','Избранное'],['me','Профиль']].map(x=>`<a class="${cur==x[0]?'on':''}" onclick="go('${x[0]}')"><i>${NI[x[0]].replace('<svg viewBox="0 0 24 24">',x[0]=='cat'?'<svg viewBox="0 0 24 24">':'<svg viewBox="0 0 24 24">')}${x[0]=='cart'&&n?'<b>'+n+'</b>':''}${x[0]=='fav'&&S.favs.length?'<b>'+S.favs.length+'</b>':''}</i>${x[1]}</a>`).join('')}
async function fav(id){const i=S.favs.indexOf(id);i<0?S.favs.push(id):S.favs.splice(i,1);api('fav',{id});T.HapticFeedback.impactOccurred('light');render()}
function go(t){tab=t;render()}
function card(p){const f=S.favs.includes(p.id),o=p.stock>0;return`<div class="c p" style="position:relative"><button onclick="fav(${p.id})" style="position:absolute;top:20px;right:20px;padding:4px 9px;border-radius:50%;background:rgba(5,8,22,.7)">${f?'❤️':'🤍'}</button><img src="${pic(p)}"><small>${esc(p.cat).toUpperCase()}</small><b>${esc(p.name)}</b><small>${o?(p.stock<=5?'Осталось '+p.stock+' шт.':'В наличии'):'Нет в наличии'}</small><div class="q"><b>${rub(p.price)}</b><button onclick="openP(${p.id})" ${o?'':'disabled'}>Выбрать</button></div></div>`}
function add(id){const p=S.products.find(x=>x.id==id);if((cart[id]||0)<p.stock){cart[id]=(cart[id]||0)+1;T.HapticFeedback.impactOccurred('light');nav()}}
function render(){nav();const v=$('#v');
 if(tab=='home')v.innerHTML=`<div class="hero"><img src="logo.jpg"><h1>VAPE HUB</h1><p>Vape Shop • Все для вас</p></div>
  <div class="row" style="margin:14px 0"><button class="g" onclick="about()">ℹ️ О нас</button><button class="g" onclick="tg('https://t.me/gumixizz')">🎧 Поддержка</button></div>
  <div class="c"><b>💰 ${S.me.points} бонусов</b><br><small style="color:var(--m)">Баллы начисляются за выполненные заказы</small></div>
  ${S.giveaways.length?'<h2>🎁 Розыгрыши</h2>'+S.giveaways.map(g=>`<div class="c gv"><b>${esc(g.title)}</b><p>${esc(g.text)}</p><small>🏆 ${esc(g.prize)}</small></div>`).join(''):''}
  <h2>Подборка</h2><div class="grid">${S.products.slice(0,6).map(card).join('')}</div>`;
 if(tab=='cat'){CS=[...CATS.map(c=>c[0]),...new Set(S.products.map(p=>p.cat).filter(c=>c&&!CATS.some(x=>x[0]==c)))];
  v.innerHTML=`<div class="q" style="margin-bottom:12px"><span style="font-size:32px;font-weight:700">Каталог</span><span id="cnt" style="background:rgba(30,40,80,.9);border-radius:16px;padding:8px 16px;font-weight:600"></span></div>
  <div class="srch"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input placeholder="Поиск по каталогу" value="${esc(qs)}" oninput="qs=this.value;list()"></div>
  <div class="catp"><div class="chips">${CS.map((c,i)=>{const k=CATS.find(x=>x[0]==c)||[c,IC.box];return`<div class="ct${c==cat?' on':''}" onclick="cat=CS[${i}];render()"><div class="ti">${k[1]}${k[2]?`<em>${k[2]}</em>`:''}</div><small>${esc(c)}</small></div>`}).join('')}</div><span class="chev">›</span></div>
  <div class="row" style="margin:12px 0"><button class="of" onclick="SO=SOS[(SOS.indexOf(SO)+1)%4];render()"><svg viewBox="0 0 24 24"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></svg>${SOL[SO]}</button><button class="of ${IN?'on':''}" onclick="IN=!IN;render()">В наличии</button></div>
  <div class="grid" id="ls"></div>`;list()}
 if(tab=='fav'){const l=S.products.filter(p=>S.favs.includes(p.id));
  v.innerHTML=`<div class="q"><span style="font-size:30px;font-weight:700">Избранное${l.length?` <span style="font-size:13px;background:#ff4d6d;border-radius:10px;padding:2px 8px;vertical-align:middle">${l.length}</span>`:''}</span>${l.length?'<button class="g" style="padding:6px 12px" onclick="clrFav()">🗑 Очистить</button>':''}</div>`+(l.length?`<div class="c q" style="margin-top:12px"><span>Сохранено: ${l.length} ${pl(l.length)}</span><button style="background:#fff;color:#111" onclick="favAll()">🧺 В корзину всё</button></div><div class="grid">${l.map(card).join('')}</div>`:`<div style="text-align:center;margin-top:60px"><div style="font-size:52px">🤍</div><h3 style="margin:10px 0">В избранном пока пусто</h3><p style="color:var(--m);margin-bottom:16px">Нажмите на сердце на карточке товара, чтобы сохранить его здесь.</p><button onclick="go('cat')">Перейти в каталог</button></div>`)}
 if(tab=='orders'){const SC={new:['НОВЫЙ','#f5a623'],work:['В РАБОТЕ','#3fc8ff'],done:['ДОСТАВЛЕН','#3ddc84'],cancel:['ОТМЕНЁН','#8d9bc7']},z=n=>String(n).padStart(2,'0');
  v.innerHTML='<div class="q"><span style="font-size:26px;font-weight:700"><a onclick="go(\'me\')" style="cursor:pointer">←</a> Мои заказы</span><button class="g" onclick="refresh()">⟳</button></div><small style="color:var(--m)">Активные и за последние 30 дней</small>'+(S.orders.length?S.orders.map(o=>{const s=SC[o.status]||SC.new,d=new Date(o.ts*1000);
  return`<div class="c" style="border-left:4px solid ${s[1]};margin-top:10px"><div class="q"><span><b>Заказ #${o.id}</b><br><small style="color:var(--m)">${z(d.getDate())}.${z(d.getMonth()+1)}, ${z(d.getHours())}:${z(d.getMinutes())}</small></span><span style="color:${s[1]};font-size:12px;font-weight:700;border:1px solid ${s[1]};border-radius:10px;padding:3px 9px">${s[0]}</span></div>
  ${JSON.parse(o.items).map(i=>`<div class="q" style="background:rgba(0,0,0,.35);border-radius:12px;padding:10px;margin-top:8px"><span>${esc(i.n)} × ${i.q}</span><span>${rub(i.p*i.q)}</span></div>`).join('')}
  <div style="margin-top:8px;color:var(--m)">📍 ${esc(o.addr)}</div><div class="q" style="border-top:1px solid var(--line);margin-top:8px;padding-top:8px"><b>Итого:</b><span style="text-align:right"><b style="color:#ff5c6c">${rub(o.total)}</b>${o.bonus?`<br><small style="color:#e0a15a">🎁 −${o.bonus} Б</small>`:''}</span></div></div>`}).join(''):'<div style="text-align:center;margin-top:70px"><div style="font-size:48px">📦</div><h3 style="margin:10px 0">У вас пока нет заказов</h3><p style="color:var(--m)">Как только вы оформите заказ в каталоге, он появится на этой странице</p></div>')}
 if(tab=='gv'){v.innerHTML=`<div class="q"><span style="font-size:26px;font-weight:700"><a onclick="go('me')" style="cursor:pointer">←</a> Розыгрыши</span><button class="g" onclick="refresh()">⟳</button></div><small style="color:var(--m)">Копи билеты за заказы и выигрывай призы</small>
  <div class="c" style="margin-top:12px;background:rgba(120,20,40,.55)"><div class="q"><span>🎟 Ваши билеты<br><b style="font-size:28px">${S.tickets}</b></span><small style="text-align:right;color:#f1c9cf">Начисляются автоматически<br>после выполнения заказа<br>(1 билет за каждые 500 ₽)</small></div></div>
  <div style="margin:16px 0 8px;color:var(--m);font-size:12px;letter-spacing:1px">АКТИВНЫЕ РОЗЫГРЫШИ</div>`+(S.giveaways.length?S.giveaways.map(g=>`<div class="c gv"><b>${esc(g.title)}</b><p>${esc(g.text)}</p><small>🏆 ${esc(g.prize)}</small></div>`).join(''):'<div class="c">Сейчас нет активных розыгрышей</div>')}
 if(tab=='cart'){CK=Object.keys(cart);const it=CK.map(k=>[S.products.find(p=>p.id==k.split('|')[0]),cart[k],k.split('|')[1]]),c=calc(it),m=S.me;
  v.innerHTML=it.length?`<h2>Корзина</h2>${it.map(([p,n,f],i)=>`<div class="c q"><span>${esc(p.name)}${f?' · '+esc(f):''}<br><small>${rub(p.price)} × ${n}</small></span><span><button class="g" onclick="inc(${i},-1)">−</button> <button onclick="inc(${i},1)">+</button></span></div>`).join('')}
  <div class="c">Сумма: ${rub(c.sub)}${c.d?`<br>Скидка ${S.levels[S.lv][2]}%: −${rub(c.d)}`:''}
  <label style="display:block;margin:8px 0"><input type="checkbox" ${SP?'checked':''} onchange="SP=this.checked;render()" style="width:auto;margin:0 6px 0 0">Списать бонусы (до 15%, доступно ${m.points})</label>${c.sp?`Бонусами: −${rub(c.sp)}<br>`:''}<b>Итого: ${rub(c.tot)}</b></div>
  <input id="ph" placeholder="Телефон" value="${esc(m.phone||'')}" oninput="S.me.phone=this.value"><input id="ad" placeholder="Адрес доставки" value="${esc(m.addr||'')}" oninput="S.me.addr=this.value"><button style="width:100%" onclick="order()">Оформить заказ</button>`
  :`<div class="c" style="text-align:center;margin-top:40px">Корзина пуста.<br><br><button onclick="go('cat')">В каталог</button></div>`}
 if(tab=='me'){const m=S.me,a=m.avatar||S.tg_photo||'logo.jpg',L=S.levels,nx=L[S.lv+1],ln='https://t.me/'+S.bot+'?start=ref_'+m.id;
  v.innerHTML=`<div class="c q" style="justify-content:flex-start;gap:14px"><img class="av" src="${esc(a)}"><div><b>${esc(m.name)}</b><br><small>${m.uname?'@'+esc(m.uname)+' • ':''}ID ${m.id} <span onclick="navigator.clipboard&&navigator.clipboard.writeText('${m.id}');T.showAlert('ID скопирован')" style="cursor:pointer">📋</span></small></div></div>
  <button class="g" style="width:100%;margin-bottom:10px" onclick="pick(async d=>{await api('avatar',{img:d});S.me.avatar=d;render()})">Загрузить свою аватарку</button>
  <div class="c"><b style="font-size:18px">💰 ${m.points} бонусов</b><br><small>${L[S.lv][0]} · Скидка ${L[S.lv][2]}%</small>
  <div class="q" style="margin-top:10px"><small>Сумма выполненных покупок:</small><b>${rub(S.spent)}</b></div>
  ${nx?`<div style="height:6px;background:rgba(120,150,255,.2);border-radius:6px;margin:8px 0"><div style="height:6px;border-radius:6px;background:linear-gradient(90deg,var(--a),var(--b));width:${Math.min(100,S.spent*100/nx[1])}%"></div></div><small>До уровня <b>${nx[0]}</b>: +${rub(nx[1]-S.spent)}</small><br>`:'<small>Максимальный уровень 🎉</small><br>'}
  <small style="color:var(--m)">1 бонус = 1 ₽ · До 15% заказа</small>
  <div class="q" style="border-top:1px solid var(--line);margin-top:10px;padding-top:10px;cursor:pointer" onclick="HS=HS?0:1;render()"><span>🕘 История начислений</span><span>${HS?'⌃':'⌄'}</span></div>${HS?hist():''}</div>
  <div class="c q"><span><b>Мои розыгрыши</b><br><small>Активных розыгрышей: ${S.giveaways.length}</small></span><button class="g" onclick="go('gv')">Все ›</button></div>
  <div class="c"><b>🎁 Пригласить друга</b><br><small>Дарим +100 бонусов за первый выполненный заказ друга</small>
  <input readonly value="${ln}" style="margin-top:10px" onclick="this.select()"><div class="row"><button class="g" onclick="navigator.clipboard&&navigator.clipboard.writeText('${ln}');T.showAlert('Ссылка скопирована')">Копировать</button><button onclick="tg('https://t.me/share/url?url='+encodeURIComponent('${ln}')+'&text='+encodeURIComponent('Заходи в VAPE HUB'))">Поделиться</button></div>
  <div class="row" style="margin-top:10px;text-align:center"><div><small>Приглашено друзей</small><br><b>${S.friends}</b></div><div><small>Заработано бонусов</small><br><b>+${S.earned} Б</b></div></div></div>
  <div class="c"><b>📍 Данные для доставки</b><br><small>Сохрани телефон и адрес, чтобы не вводить их при каждом заказе.</small>
  <input id="rn" placeholder="Имя получателя" value="${esc(m.rname||'')}" style="margin-top:10px"><input id="rp" placeholder="+7 (999) 000-00-00" value="${esc(m.phone||'')}"><input id="ra" placeholder="Город, улица, дом, кв." value="${esc(m.addr||'')}"><button style="width:100%" onclick="saveC()">Сохранить контакты</button></div>
  ${S.admin?'<button style="width:100%;margin-bottom:10px" onclick="go(\'adm\')">⚙️ Админка</button>':''}<div class="c q" onclick="go('orders')"><span><b>Мои заказы</b><br><small>История покупок и статусы доставки</small></span><span>›</span></div>
  <div class="c q" onclick="tg('https://t.me/gumixizz')"><span><b>Поддержка</b><br><small>Написать менеджеру в Telegram</small></span><span>🎧</span></div>`}
 if(tab=='adm')admin();
}
const st=s=>({new:'Новый',work:'В работе',done:'Выполнен',cancel:'Отменён'}[s]||s);
function list(){let l=S.products.filter(p=>(cat=='Все'||p.cat==cat)&&(!IN||p.stock>0)&&p.name.toLowerCase().includes(qs.toLowerCase()));
 l.sort(SO=='alpha'?(a,b)=>a.name.localeCompare(b.name,'ru'):SO=='desc'?(a,b)=>b.price-a.price:SO=='asc'?(a,b)=>a.price-b.price:(a,b)=>(b.sold-a.sold)||(b.id-a.id));
 $('#ls').innerHTML=l.map(card).join('')||'<div class="c">Ничего не найдено</div>';$('#cnt').textContent=l.length+' '+pl(l.length)}
function dec(id){cart[id]--;if(!cart[id])delete cart[id];render()}
async function order(){const ph=$('#ph').value.trim(),ad=$('#ad').value.trim();if(!ph||!ad)return T.showAlert('Укажи телефон и адрес');
 const r=await api('order',{items:Object.keys(cart).map(k=>({id:+k.split('|')[0],f:k.split('|')[1],qty:cart[k]})),phone:ph,addr:ad,spend:SP});
 if(r.err)return T.showAlert(r.err);cart={};SP=false;await load();T.showAlert('Заказ #'+r.ok+' принят. Менеджер свяжется с тобой.');go('me')}
function about(){$('#modal').innerHTML=`<div class="m"><div class="hero"><img src="logo.jpg"><h1>VAPE HUB</h1><p>Vape Shop • Все для вас</p></div>
 <div class="c" style="margin-top:14px">🕐 Работаем круглосуточно (24/7)</div>
 <div class="c">🚗 Доставка по всему городу. Стоимость и условия обсуждаем индивидуально — зависит от района и времени.</div>
 <div class="c">🔞 18+. Информация носит ознакомительный характер.</div>
 <button style="width:100%;margin-bottom:8px" onclick="tg('https://t.me/gumixizz')">Поддержка</button>
 <button class="g" style="width:100%;margin-bottom:8px" onclick="tg('https://t.me/vaapehab')">Telegram-канал</button>
 <button class="g" style="width:100%" onclick="$('#modal').innerHTML=''">Закрыть</button></div>`}
// ---- админка
const I=(id,ph,t='text')=>`<input id="${id}" placeholder="${ph}" type="${t}">`;
async function admin(){const r=await api('orders');const v=$('#v');
 v.innerHTML=`<h2>Товар</h2><div class="c"><input type="hidden" id="pid">${I('pn','Название')}<select id="pc">${CATS.slice(1).map(c=>`<option>${c[0]}</option>`).join('')}</select>${I('pp','Цена ₽','number')}${I('ps','Количество (если без вкусов)','number')}<textarea id="pf" rows="4" placeholder="Вкусы, по одному в строке:&#10;Ананас: 3&#10;Манго: 2"></textarea>
 <div class="row"><button class="g" onclick="pick(d=>{P=d;T.showAlert('Фото выбрано')})">Фото</button><button onclick="saveP()">Сохранить</button></div></div>
 ${S.products.map(p=>`<div class="c q"><span>${esc(p.name)}<br><small>${rub(p.price)} • ${p.stock} шт.</small></span><span><button class="g" onclick="editP(${p.id})">✎</button> <button class="g" onclick="delP(${p.id})">✕</button></span></div>`).join('')}
 <h2>Розыгрыши</h2><div class="c">${I('gt','Название')}${I('gx','Описание')}${I('gp','Приз')}<button style="width:100%" onclick="addG()">Добавить (появится сверху)</button></div>
 ${S.giveaways.map(g=>`<div class="c q"><span>${esc(g.title)}</span><button class="g" onclick="delG(${g.id})">✕</button></div>`).join('')}
 <h2>Баллы</h2><div class="c">${I('bu','ID пользователя','number')}${I('bd','Сколько (минус — снять)','number')}<button style="width:100%" onclick="pts()">Применить</button></div>
 <h2>Админы</h2><div class="c">${I('au','ID пользователя','number')}<div class="row"><button onclick="adm1(1)">Добавить</button><button class="g" onclick="adm1(0)">Снять</button></div></div>
 <h2>Заказы</h2>${r.orders.map(o=>`<div class="c">#${o.id} • ${rub(o.total)} • <b>${st(o.status)}</b><br><small>${esc(o.name||'')} ${o.uname?'@'+esc(o.uname):''} ID ${o.uid}<br>${esc(JSON.parse(o.items).map(i=>i.n+' ×'+i.q).join(', '))}<br>📞 ${esc(o.phone)} 📍 ${esc(o.addr)}</small>
 <div class="row" style="margin-top:8px"><button class="g" onclick="ost(${o.id},'work')">В работу</button><button class="g" onclick="ost(${o.id},'done')">Выполнен</button><button class="g" onclick="ost(${o.id},'cancel')">Отмена</button></div></div>`).join('')}`}
const V=id=>$('#'+id).value;
async function saveC(){const d={rname:V('rn'),phone:V('rp'),addr:V('ra')};await api('contacts',d);Object.assign(S.me,d);T.showAlert('Контакты сохранены')}
async function ad(act,d){const r=await api(act,d);if(r.err)T.showAlert(r.err);await load();admin()}
function saveP(){ad('prod_save',{id:V('pid'),name:V('pn'),cat:V('pc'),price:V('pp'),stock:V('ps'),flavors:V('pf'),photo:P});P=''}
function editP(id){const p=S.products.find(x=>x.id==id);$('#pid').value=id;$('#pn').value=p.name;$('#pc').value=p.cat;$('#pp').value=p.price;$('#ps').value=p.stock;$('#pf').value=fls(p).map(f=>f.n+': '+f.s).join('\n');scrollTo(0,0)}
const delP=id=>confirm('Удалить товар?')&&ad('prod_del',{id});
const addG=()=>ad('gv_add',{title:V('gt'),text:V('gx'),prize:V('gp')});
const delG=id=>ad('gv_del',{id});
const pts=()=>ad('points',{uid:V('bu'),delta:V('bd')});
const adm1=on=>ad('admin',{uid:V('au'),on});
const ost=(id,status)=>ad('order_status',{id,status});
const refresh=async()=>{await load();render()};
async function load(){try{S=await api('init');if(!S.me)throw 0;Object.keys(cart).forEach(k=>{if(!S.products.some(p=>p.id==k.split('|')[0]))delete cart[k]});nav();return true}catch(e){$('#v').innerHTML='<div class="c">Нет связи с магазином. Проверь, что бот запущен на Bothost.</div>';return false}}
load().then(ok=>ok&&render());
</script></body></html>
