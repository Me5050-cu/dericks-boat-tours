{
const $=id=>document.getElementById(id);
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
/* Set to the clip path once media/hero.mp4 exists; the hero then scrubs it with scroll. */
const HERO_CLIP='';

/* ---------- booking ---------- */
const VENMO_USER='Derick-Zwerneman'; // Derick's Venmo username, without the @
const PRICE=500,MAX=13;
const times=[];for(let m=17*60+30;m<=21*60+30;m+=30){const h=Math.floor(m/60),mm=String(m%60).padStart(2,'0');times.push({v:`${h}:${mm}`,l:`${h-12}:${mm} PM`,s:`${h-12}:${mm}`,dusk:m<18*60})}
const state={date:'',time:'',guests:2};
$('board').innerHTML=times.map(t=>`<li><button type="button" data-v="${t.v}"><div><b>${t.s}</b><span class="sr-only"> PM</span> <small>${t.dusk?'dusk':'full dark'}</small></div><span>Book →</span></button></li>`).join('');
$('slots').innerHTML=times.map(t=>`<button type="button" class="slot" data-v="${t.v}" aria-pressed="false">${t.l}</button>`).join('');
$('bGuests').innerHTML=Array.from({length:MAX},(_,i)=>`<option value="${i+1}"${i===1?' selected':''}>${i+1} ${i?'people':'person'}</option>`).join('');
const d=$('bDate'),pad=n=>String(n).padStart(2,'0'),now=new Date();
d.min=`${now.getFullYear()}-${pad(now.getMonth()+1)}-${pad(now.getDate())}`;
const fmtDate=s=>{const [y,m,dd]=s.split('-').map(Number);return new Date(y,m-1,dd).toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'})};
const render=()=>{
  $('tDate').textContent=state.date?fmtDate(state.date):'Pick a date';
  $('tTime').textContent=state.time?times.find(t=>t.v===state.time).l:'Pick a time';
  $('tGuests').textContent=`${state.guests} of ${MAX}`;
  for(const b of $('slots').querySelectorAll('.slot'))b.setAttribute('aria-pressed',String(b.dataset.v===state.time));
};
$('board').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;state.time=b.dataset.v;render();$('book').scrollIntoView({behavior:RM?'auto':'smooth'})});
$('slots').addEventListener('click',e=>{const b=e.target.closest('.slot');if(!b)return;state.time=b.dataset.v;render()});
d.addEventListener('change',()=>{state.date=d.value;render()});
$('bGuests').addEventListener('change',e=>{state.guests=Number(e.target.value);render()});
$('payBtn').addEventListener('click',()=>{
  const note=$('bNote');
  const missing=[!state.date&&'a night',!state.time&&'a time'].filter(Boolean);
  if(missing.length){note.textContent=`Please pick ${missing.join(' and ')}.`;return}
  const slot=times.find(t=>t.v===state.time).l;
  // Only trip details go in the Venmo note: Venmo payments can be public, so no names or phone numbers.
  const memo=`Boat tour ${fmtDate(state.date)} ${slot}, ${state.guests} guests`;
  note.textContent='Opening Venmo. Set the payment to Private, then text Derick to confirm your time.';
  window.location.href=`https://venmo.com/${encodeURIComponent(VENMO_USER)}?txn=pay&amount=${PRICE}&note=${encodeURIComponent(memo)}`;
});
render();

/* ---------- string of lights ---------- */
const cols=['#f6c56b','#d2412f','#f6f1e7','#5fc29a','#f6c56b','#6fa8ff'];
let sv='<path d="M0 14 Q100 60 200 14 T400 14 T600 14 T800 14 T1000 14 T1200 14" fill="none" stroke="#2a3a44" stroke-width="2"/>';
const bulbs=[];for(let i=0;i<24;i++){const x=25+i*48.0,seg=(x%200)/200,y=14+Math.sin(seg*Math.PI)*23+6;bulbs.push(`<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="7" style="--c:${cols[i%cols.length]}"/>`)}
$('string').innerHTML=sv+bulbs.join('');
const bulbEls=[...$('string').querySelectorAll('circle')];

/* ---------- statement words ---------- */
const st=$('statement');
const raw=st.textContent.split(' ');const hotFrom=raw.lastIndexOf('best');
st.innerHTML=raw.map((w,i)=>`<span class="w${i>=hotFrom?' hot':''}">${w}</span>`).join(' ');
const words=[...st.querySelectorAll('.w')];

/* ---------- route map ---------- */
let seed=11;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const shore='M0 130 C160 100 300 150 460 120 C640 86 780 140 960 106 C1060 88 1140 100 1200 94';
const routeD='M150 300 C260 240 360 224 480 228 C620 234 720 206 860 200 C960 196 1030 220 1050 256 C1010 300 900 300 780 292 C620 282 480 304 330 312 C250 316 190 314 150 300';
const lc=['#f6c56b','#ffffff','#e25a4a','#9fd3c7'];
let houses='',refl='';
for(let i=0;i<80;i++){const x=rnd()*1200,y=104+Math.sin(x/90)*14+rnd()*22,c=lc[i%4],r=(rnd()*2+1.4).toFixed(1);houses+=`<circle class="hl" data-x="${x.toFixed(0)}" cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${r}" fill="${c}" opacity=".18"/>`;refl+=`<rect class="hr" data-x="${x.toFixed(0)}" x="${(x-1).toFixed(0)}" y="${(y+24).toFixed(0)}" width="2" height="${(10+rnd()*34).toFixed(0)}" fill="${c}" opacity="0"/>`}
$('routeSvg').innerHTML=`<defs><filter id="gl"><feGaussianBlur stdDeviation="3"/></filter></defs><rect width="1200" height="420" fill="#091219"/><path d="${shore} L1200 0 L0 0Z" fill="#0f1d26"/><path d="${shore}" fill="none" stroke="#1f3340" stroke-width="2"/>${refl}${houses}<path d="${routeD}" fill="none" stroke="#1f3340" stroke-width="2.5" stroke-dasharray="6 9"/><path id="rpath" d="${routeD}" fill="none" stroke="#f6c56b" stroke-width="3" stroke-linecap="round"/><circle id="rboat" r="9" fill="#f6c56b" filter="url(#gl)"/><circle id="rboat2" r="5" fill="#fff"/><circle cx="150" cy="300" r="10" fill="#d2412f" stroke="#fff" stroke-width="3"/><text x="150" y="350" fill="#f6f1e7" font-family="Inter" font-size="16" font-weight="600" text-anchor="middle">Dock by Mozart's</text><text x="640" y="180" fill="#9fb0b8" font-family="Inter" font-size="15" text-anchor="middle">Lit lakefront homes and docks</text><text x="1050" y="336" fill="#9fb0b8" font-family="Inter" font-size="15" text-anchor="middle">Turn for home</text>`;
const rpath=$('rpath'),rlen=rpath.getTotalLength(),rb=$('rboat'),rb2=$('rboat2');
rpath.style.strokeDasharray=rlen;rpath.style.strokeDashoffset=rlen;
const hls=[...document.querySelectorAll('.hl')],hrs=[...document.querySelectorAll('.hr')];
const rsteps=[...$('rsteps').querySelectorAll('li')];
const setRoute=p=>{
  rpath.style.strokeDashoffset=rlen*(1-p);
  const pt=rpath.getPointAtLength(rlen*p);rb.setAttribute('cx',pt.x);rb.setAttribute('cy',pt.y);rb2.setAttribute('cx',pt.x);rb2.setAttribute('cy',pt.y);
  const reach=p<.5?150+p*2*920:1070;
  hls.forEach((h,i)=>{const on=+h.dataset.x<reach+60;h.setAttribute('opacity',on?'1':'.18')});
  hrs.forEach(h=>{h.setAttribute('opacity',+h.dataset.x<reach+60?'.35':'0')});
  rsteps.forEach(li=>li.classList.toggle('on',p>=+li.dataset.at));
};

/* ---------- reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

/* ---------- boat walkthrough ---------- */
const pics=[...$('pics').querySelectorAll('img')],wsteps=[...document.querySelectorAll('.wstep')];
const wio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const i=+e.target.dataset.i;wsteps.forEach(s=>s.classList.toggle('on',s===e.target));pics.forEach((p,j)=>p.classList.toggle('on',j===i));$('ptag').textContent=e.target.dataset.t}),{rootMargin:'-45% 0px -45% 0px'});
wsteps.forEach(s=>wio.observe(s));

/* ---------- hero clip (optional, scroll-scrubbed) ---------- */
const vid=$('heroVid');let vidOK=false;
if(HERO_CLIP&&!RM){vid.src=HERO_CLIP;vid.addEventListener('loadeddata',()=>{vidOK=true;vid.classList.add('ready');onScroll()},{once:true});vid.load()}

/* ---------- scroll loop ---------- */
const glance=document.querySelector('.glance'),nav=$('nav'),film=document.querySelector('.film'),frame=$('frame'),img=$('heroImg'),hcopy=$('hcopy'),route=$('evening'),reel=$('reel'),track=$('track'),closeBg=$('closeBg');
const trackImgs=[...track.querySelectorAll('img')];
let tick=false;
const frameFn=()=>{
  tick=false;
  const vh=innerHeight,y=scrollY,wide=innerWidth>760;
  nav.classList.toggle('solid',y>vh*.5);
  // statement + string
  const sb=st.getBoundingClientRect(),sp=RM?1:clamp((vh*.9-sb.top)/(sb.height+vh*.4),0,1);
  const n=Math.round(sp*words.length);words.forEach((w,i)=>w.classList.toggle('on',i<n));
  const nb=Math.round(sp*1.4*bulbEls.length);bulbEls.forEach((b,i)=>b.classList.toggle('on',i<nb));
  if(RM||!wide){frame.style.clipPath='';img.style.transform='';hcopy.style.opacity='';hcopy.style.transform='';track.style.transform='';setRoute(1);return}
  // hero: push in, then frame closes in
  const fr=film.getBoundingClientRect(),p=clamp(-fr.top/(fr.height-vh),0,1);
  img.style.transform=`scale(${1+p*.18}) translateY(${p*-3}%)`;
  if(vidOK&&vid.duration){vid.currentTime=Math.min(vid.duration-.05,p*vid.duration);vid.style.transform=`scale(${1+p*.06})`}
  const q=clamp((p-.45)/.55,0,1),ix=q*6,iy=q*10,r=q*28;
  frame.style.clipPath=`inset(${iy}% ${ix}% ${iy}% ${ix}% round ${r}px)`;
  hcopy.style.opacity=1-p*1.8;glance.style.opacity=1-p*2;hcopy.style.transform=`translateY(${-p*70}px)`;
  // route
  const rr=route.getBoundingClientRect();setRoute(clamp(-rr.top/(rr.height-vh)*1.15,0,1));
  // reel
  const rl=reel.getBoundingClientRect(),t=clamp(-rl.top/(rl.height-vh),0,1);
  const max=track.scrollWidth-innerWidth;track.style.transform=`translateX(${-t*Math.max(0,max)}px)`;
  trackImgs.forEach(im=>{const b=im.parentElement.getBoundingClientRect();const c=(b.left+b.width/2)/innerWidth-.5;im.style.transform=`scale(1.12) translateX(${c*-6}%)`});
  // closing parallax
  const cb=closeBg.parentElement.getBoundingClientRect();closeBg.style.transform=`translateY(${(cb.top/vh)*-60}px)`;
};
const onScroll=()=>{if(!tick){tick=true;requestAnimationFrame(frameFn)}};
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);
frameFn();
}
