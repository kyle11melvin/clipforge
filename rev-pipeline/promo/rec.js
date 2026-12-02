// Records the real prototype being used, frame by frame, with a drawn cursor and captions.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=path.join(__dirname,'fr');const ONLY=process.argv[2]||'';const FPS=25;
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1.5,timezoneId:'America/Los_Angeles'});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.clock.install({time:new Date('2026-12-02T09:30:00-08:00')});
await p.goto('file://'+path.resolve(__dirname,'../index.html'));
await p.addStyleTag({content:`
 #pcur{position:fixed;left:0;top:0;z-index:90;width:26px;height:26px;pointer-events:none;transform:translate(640px,360px)}
 #pcur svg{width:26px;height:26px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.7))}
 #pcur.dn::after{content:"";position:absolute;left:-14px;top:-14px;width:40px;height:40px;border-radius:50%;border:3px solid #48C8D0;opacity:.9}
 #pcap{position:fixed;left:50%;bottom:30px;transform:translateX(-50%);z-index:80;max-width:1040px;width:max-content;padding:11px 22px;border-radius:12px;background:rgba(0,0,0,.86);border:1px solid rgba(255,255,255,.22);box-shadow:0 20px 50px -10px #000;font:800 24px/1.25 "Nunito Sans",system-ui,sans-serif;color:#fff;text-align:center;pointer-events:none}
 #pcap:empty{display:none}#pcap em{font-style:normal;color:#48C8D0}
 #ptag{position:fixed;right:14px;bottom:8px;z-index:80;font:700 10px "Nunito Sans",system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.55);pointer-events:none}
 #pcard{position:fixed;inset:0;z-index:85;background:#0A0B0B;display:none;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;pointer-events:none}
 #pcard.on{display:flex}#pcard .k{font:800 15px "Nunito Sans",sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#48C8D0}
 #pcard h3{font:400 104px/1 "Anton","Arial Narrow",Impact,sans-serif;text-transform:uppercase;margin:0;color:#fff;letter-spacing:.01em}#pcard h3 em{font-style:normal;color:#48C8D0}
 #pcard p{font:600 26px/1.35 "Nunito Sans",sans-serif;color:#C9CBCE;margin:0;max-width:900px}#pcard small{font:700 14px "Nunito Sans",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.5);margin-top:16px}
 #pghost{position:fixed;z-index:88;pointer-events:none;opacity:.92;transform:rotate(-2deg);box-shadow:0 30px 60px -10px #000,0 0 30px -4px rgba(72,200,208,.8);border-radius:14px}
 .in{animation:none!important}.sheet{animation:none!important}html{scroll-behavior:auto!important}*{scroll-behavior:auto!important}`});
await p.evaluate(()=>{const mk=(id,h)=>{const d=document.createElement('div');d.id=id;d.innerHTML=h||'';document.body.appendChild(d);return d};
 mk('pcur','<svg viewBox="0 0 24 24"><path d="M4 2l15 9-6.5 1.6L9 19z" fill="#fff" stroke="#000" stroke-width="1.4" stroke-linejoin="round"/></svg>');mk('pcap');mk('ptag').textContent='Prototype · sample data';mk('pcard');
 // smooth scrolling inside the app is replaced by instant jumps so every frame is settled
 const o=Element.prototype.scrollIntoView;Element.prototype.scrollIntoView=function(a){return o.call(this,Object.assign({},typeof a==='object'?a:{}, {behavior:'auto'}))};window.scrollTo=(x=>function(a,b){return typeof a==='object'?x.call(window,{...a,behavior:'auto'}):x.call(window,a,b)})(window.scrollTo)});
let n=0,cx=640,cy=360,scene='';const active=()=>!ONLY||ONLY===scene;
const shot=async()=>{if(active())await p.screenshot({path:path.join(OUT,String(n).padStart(5,'0')+'.jpg'),type:'jpeg',quality:93});n++};
const fr=async k=>{for(let i=0;i<k;i++){await p.clock.runFor(1000/FPS);await shot()}};
const setCur=(x,y)=>p.evaluate(([x,y])=>{document.getElementById('pcur').style.transform=`translate(${x}px,${y}px)`},[x,y]);
const cap=t=>p.evaluate(t=>{document.getElementById('pcap').innerHTML=t},t||'');
const card=(k,h,pp,s)=>p.evaluate(([k,h,pp,s])=>{const c=document.getElementById('pcard'),cu=document.getElementById('pcur'),tg=document.getElementById('ptag');cu.style.display=h?'none':'';tg.style.display=h?'none':'';if(!h){c.className='';return}c.innerHTML=`<div class="k">${k}</div><h3>${h}</h3><p>${pp}</p>${s?`<small>${s}</small>`:''}`;c.className='on'},[k,h,pp,s]);
const pos=async(sel,dx,dy)=>{const el=typeof sel==='string'?p.locator(sel).first():sel;await el.scrollIntoViewIfNeeded();const bx=await el.boundingBox();return [bx.x+(dx??bx.width/2),bx.y+(dy??bx.height/2)]};
const glide=async(x,y,k=10)=>{const sx=cx,sy=cy;for(let i=1;i<=k;i++){const t=i/k,e=1-Math.pow(1-t,3);cx=sx+(x-sx)*e;cy=sy+(y-sy)*e;await setCur(cx,cy);await fr(1)}};
const to=async(sel,k)=>{const [x,y]=await pos(sel);await glide(x,y,k)};
const click=async(sel,after=6,k)=>{await to(sel,k);await p.evaluate(()=>document.getElementById('pcur').classList.add('dn'));await fr(2);await p.locator(sel).first().click();await p.evaluate(()=>document.getElementById('pcur').classList.remove('dn'));await fr(after)};
const type=async(sel,text,per=2,after=6)=>{await p.locator(sel).first().focus();let i=0;for(const ch of text){await p.keyboard.type(ch);if(++i%per===0)await fr(1)}await fr(after)};
const sc=s=>{scene=s};
const S=fn=>p.evaluate(fn);

// ---------- 0 title
sc('title');await card('A prototype for REV Mortgage','REV <em>Pipeline</em>','One place for the loan officer, the processor and the manager.','Every screen in this video is the real prototype, running on sample data');await fr(80);
await S(()=>{st.signed=true;st.role='lo';st.view='today';render();scrollTo(0,0)});await p.clock.runFor(1500);await card();
// ---------- 1 today
sc('today');await cap('The loan officer’s day: <em>who to call, what’s due, what’s closing.</em>');await setCur(1000,560);cx=1000;cy=560;await fr(55);
await cap('Something comes up mid-call. <em>Jot it down.</em>');await click('#jot-t',3);await type('#jot-t','Send Priti her numbers before I leave',2,4);await click('#jot [type=submit]',34);
// ---------- 2 pipeline
sc('pipe');await cap('Every buyer, <em>every stage.</em>');await click('[data-v=pipe]',45);
await cap('The offer is accepted. <em>Drag the card to In Contract.</em>');
{const [x,y]=await pos('[data-drag=hk]');await glide(x,y,12);const bx=await p.locator('[data-drag=hk]').boundingBox();
 await p.evaluate(([l,t,w])=>{const s=document.querySelector('[data-drag=hk]'),g=s.cloneNode(true);g.id='pghost';g.style.cssText=`left:${l}px;top:${t}px;width:${w}px;margin:0`;document.body.appendChild(g);s.style.opacity='.25'},[bx.x,bx.y,bx.width]);await fr(4);
 const [tx,ty]=await pos('#col-3',undefined,150);const sx=cx,sy=cy;for(let i=1;i<=18;i++){const t=i/18,e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;cx=sx+(tx-sx)*e;cy=sy+(ty-sy)*e;await setCur(cx,cy);await p.evaluate(([l,t])=>{const g=document.getElementById('pghost');g.style.left=l+'px';g.style.top=t+'px'},[bx.x+(cx-sx),bx.y+(cy-sy)]);if(i===12)await p.evaluate(()=>document.getElementById('col-3').classList.add('over'));await fr(1)}
 await p.evaluate(()=>{document.getElementById('pghost').remove()});await p.dragAndDrop('[data-drag=hk]','#col-3');await fr(40)}
await cap('Contract dates, agents, title and builder, <em>captured once.</em>');
await click('#ct-ad',2);await type('#ct-ad','214 Sample Ridge, San Antonio',2,3);
await click('#ct-ti',2);await type('#ct-ti','Summit Title',2,3);
await click('#ct-bu',6);await type('#ct-bu','da',1,12);await click('#ct-bu-res [data-pickag]',14);
await click('#ctf [type=submit]',20);
// ---------- 3 story + handoff
sc('story');await cap('Next, the loan story: <em>what the processor needs to know.</em>');await fr(20);
await type('#st-income','Hospital pharmacist, 6 years. Salaried.',2,3);
await type('#st-credit','Mid score 742. No lates.',2,3);
await click('#st-assets',2);await type('#st-assets','3.5% down from savings, gift letter in the file.',2,8);
await click('#story [type=submit]',30);
await cap('One button hands the file off. <em>The processor gets the file, a task and a notification.</em>');await fr(20);
await click('[data-a=adv]',55);
// ---------- 4 processor
sc('proc');await cap('The <em>processor’s</em> side of the same file.');await click('#role [data-r=pr]',50);
await click('#bell',40);await click('#notes [data-note]',40);
await cap('The underwriter’s approval arrives. <em>Paste it in.</em>');
await click('[data-a=paste]',12);await S(()=>{const t=document.getElementById('ta');t.value=APPROVAL;t.scrollTop=0});await fr(55);
await cap('Out comes a list <em>the borrower can actually read,</em> sorted by who owes what.');await click('[data-a=convert]',75);
await cap('The underwriter’s wording is always <em>one click away.</em>');await click('[data-a=raw]',45);await click('[data-a=plain]',25);
await cap('<em>Email to client:</em> only what the borrower owes, already written.');await click('[data-a=cmail]',85);
await click('#modal [data-a=close]',8);
// ---------- 5 threads
sc('thread');await cap('Questions stay on the file. <em>Tag a teammate.</em>');
await click('#say-t',4);await type('#say-t','Approval is in. @ky',1,14);await click('#say-res [data-mention]',8);await type('#say-t','can you nudge Hana for her paystubs?',2,8);
await click('#say [type=submit]',40);
await cap('It lands in <em>their</em> notifications.');await click('#role [data-r=lo]',30);await click('#bell',60);
// ---------- 6 manager
sc('mgr');await p.mouse.click(5,400);await cap('The <em>manager</em> sees the whole branch.');await click('#role [data-r=mg]',55);
await cap('The Morning Report builds itself <em>from the same files.</em>');await click('[data-v=mr]',50);
await cap('Tap “Need attention” to see <em>what’s at risk before closing.</em>');await click('[data-a=mrattn]',80);
// ---------- 7 end
sc('end');await cap('');await card('REV Pipeline','Lead To <em>Keys.</em>','Loan officer, processor and manager on one screen.<br>I’d like 20 minutes to walk you through it.','Prototype · sample data · not yet a live system');await fr(110);
fs.writeFileSync(path.join(__dirname,'frames.txt'),String(n));console.log('frames',n,'seconds',(n/FPS).toFixed(1),'errors',errs);await b.close()})().catch(e=>{console.error('FAILED',e.message.split('\n').slice(0,6).join(' | '));process.exit(1)});
