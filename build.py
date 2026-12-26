import os; R=os.path.dirname(os.path.abspath(__file__))
html=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Counterweight rebrand</title>
<meta name="description" content="A concept rebrand for Counterweight, a fictional lift maintenance company. Three views: brand guide, working homepage with a lift you can send between floors, and an eight-slide business proposal. Flat primer pink, dark oxide and red, with tall condensed type.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap">
<style>
:root{--primer:#F4B9C4;--oxide:#4B0F1C;--brake:#D12E12;--enamel:#FFFDFB;--galv:#C9CDD0;color-scheme:light}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--primer);color:var(--oxide);font:400 17px/1.5 Archivo,Arial,sans-serif;overflow-x:clip}
h1,h2,h3,p,ul,ol,figure,dl,dd{margin:0;padding:0}ul,ol{list-style:none}
h1,h2,h3{font-weight:750;font-stretch:75%;line-height:.95;text-wrap:balance}
h1{font-size:clamp(46px,7.6vw,104px)}h2{font-size:clamp(36px,5vw,66px)}h3{font-size:26px;line-height:1.05}
p{max-width:62ch}a{color:inherit}img,svg{display:block;max-width:100%}
button,input{font:inherit;color:inherit;border-radius:0}
:focus-visible{outline:3px solid var(--brake);outline-offset:3px}
.num{font-weight:800;font-stretch:62%;line-height:.85}
.band{padding:clamp(48px,7vw,104px) max(5vw,18px)}
.in{max-width:1240px;margin:auto}
.ox{background:var(--oxide);color:var(--enamel)}.en{background:var(--enamel)}.gv{background:var(--galv)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px)}
.lo{padding-top:clamp(0px,9vw,130px)}
.btn{display:inline-flex;align-items:center;min-height:52px;padding:0 24px;background:var(--brake);color:var(--enamel);font-weight:700;text-decoration:none;border:0;cursor:pointer}
.lead{font-size:clamp(18px,1.7vw,22px);line-height:1.4;margin-top:24px}
#top{position:sticky;top:0;z-index:9;background:var(--oxide);color:var(--enamel);display:flex;gap:4px 28px;align-items:center;padding:0 max(5vw,18px);flex-wrap:wrap}
#top b{font-size:15px;margin-right:auto;padding:8px 0}
#top nav{display:flex}#top nav a{padding:0 14px;min-height:48px;display:flex;align-items:center;text-decoration:none;font-size:15px}
#top nav a[aria-current]{background:var(--primer);color:var(--oxide);font-weight:700}
main>section[hidden]{display:none}
.logo{display:flex;align-items:center;gap:.4em;font-weight:700;font-size:24px;line-height:1}.logo svg{height:1.3em;width:auto}
/* brand */
.hero{min-height:min(760px,calc(100vh - 48px));display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);overflow:hidden}
.hero>div:first-child{padding:clamp(40px,6vw,90px) 24px 48px max(5vw,18px);align-self:end}
.bars{display:grid;grid-template-columns:1fr 1fr;gap:clamp(10px,2vw,28px);padding-right:max(5vw,18px)}
.bars i{background:var(--oxide);height:66%;min-height:220px}.bars i:first-child{align-self:end}
@media(prefers-reduced-motion:no-preference){.bars i{animation:up 1.4s cubic-bezier(.6,0,.2,1) both}.bars i:first-child{animation-name:dn}@keyframes up{from{transform:translateY(51%)}}@keyframes dn{from{transform:translateY(-51%)}}}
.sw{display:grid;grid-template-columns:3fr 2.2fr 1fr 1.6fr 1.2fr;min-height:400px}
.sw div{padding:22px 18px;display:flex;flex-direction:column;justify-content:space-between;gap:24px;font-size:15px}.sw div:nth-child(even){padding-top:110px}.sw h3{margin-bottom:8px}
.rule{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:48px}
.rule figure>div{height:190px;background:var(--primer);display:flex;align-items:center;justify-content:center}.rule svg{height:84px}.rule figcaption{margin-top:10px;font-size:15px}
.spec{font-size:clamp(130px,41vw,560px);margin-top:40px;white-space:nowrap}
.say{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0}.say>div{padding:clamp(24px,4vw,56px)}.say li{font-size:clamp(20px,2.1vw,28px);line-height:1.2;margin-top:26px;font-stretch:88%}
.say .no li{text-decoration:line-through;text-decoration-thickness:2px}
/* site */
.snav{display:flex;align-items:center;gap:28px;padding:22px 0;flex-wrap:wrap}.snav .logo{margin-right:auto}.snav a{text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
.shero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:clamp(24px,4vw,64px);align-items:end}
.shero>div:first-child{padding:24px 0 72px}
#car,#cw,#rp1,#rp2{transition:transform 1.5s cubic-bezier(.5,0,.2,1)}
@media(prefers-reduced-motion:reduce){#car,#cw{transition:none}}
.call{display:flex;flex-wrap:wrap;gap:8px;margin-top:30px;align-items:center}.call button{width:52px;height:52px;border:0;background:var(--enamel);font-weight:800;font-stretch:75%;font-size:24px;cursor:pointer}.call button[aria-pressed=true]{background:var(--oxide);color:var(--enamel)}.call span{width:100%;font-size:15px}
.serv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0}.serv li{padding:30px 30px 34px}.serv li:nth-child(1){background:var(--primer);margin-top:90px;margin-bottom:-0px}.serv li:nth-child(2){background:var(--galv);margin-bottom:90px}.serv li:nth-child(3){background:var(--oxide);color:var(--enamel);margin-top:90px}.serv p{margin-top:14px}.serv .num{font-size:88px;display:block;margin-bottom:40px}
.steps li{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);gap:24px;padding:22px 0;border-top:2px solid var(--enamel)}.steps .num{font-size:54px}
.rep{background:var(--primer);color:var(--oxide);padding:clamp(22px,3vw,40px)}.rep dl{display:grid;grid-template-columns:minmax(0,130px) minmax(0,1fr);gap:14px 18px;margin-top:26px}.rep dt{font-weight:700}
form label{display:block;font-weight:700;margin-bottom:18px}form input{display:block;width:100%;min-height:52px;border:2px solid var(--oxide);background:var(--enamel);padding:0 14px;margin-top:6px;font-size:17px}
/* deck */
#deck{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:20px;margin-top:32px;scrollbar-width:none}
.sl{flex:0 0 100%;scroll-snap-align:start;container-type:inline-size;background:var(--primer)}
.sl>div{--u:1cqw;aspect-ratio:16/9;padding:calc(5*var(--u));display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:calc(5*var(--u));font-size:calc(2.1*var(--u));line-height:1.4;position:relative;overflow:hidden}
.sl h2{font-size:calc(5.6*var(--u))}.sl h3{font-size:calc(2.7*var(--u))}.sl .num{font-size:calc(17*var(--u))}.sl .logo{font-size:calc(1.9*var(--u))}
.sl .b{align-self:end}.sl p+p,.sl h2+p{margin-top:calc(1.6*var(--u))}
.sl.ox{background:var(--oxide)}.sl.en{background:var(--enamel)}.sl.gv{background:var(--galv)}
.bar{display:grid;grid-template-columns:30% 1fr;gap:1em;align-items:center;margin-top:1em}.bar i{display:flex;align-items:center;justify-content:flex-end;height:2.5em;background:var(--oxide);color:var(--enamel);font-style:normal;font-weight:700;padding-right:.5em}
.sl table{width:100%;border-collapse:collapse}.sl td{padding:.7em 0;border-top:2px solid var(--oxide)}.sl td:last-child{text-align:right;font-weight:700;white-space:nowrap}
.sl .ti{grid-template-rows:auto 1fr}.ti i{position:absolute;width:17%;height:66%;background:var(--oxide);right:24%;bottom:0}.ti i+i{right:5%;top:0;bottom:auto}.sl ol li{padding:.8em 0;border-top:2px solid currentColor}.sl ol b{display:block}
.ctl{display:flex;gap:10px;align-items:center;margin-top:20px}.ctl button{min-height:48px;padding:0 20px;border:0;background:var(--oxide);color:var(--enamel);cursor:pointer;font-weight:700}
footer{font-size:15px}
@media(max-width:760px){
.two,.hero,.shero,.say,.serv,.cmp{grid-template-columns:minmax(0,1fr)}.lo{padding-top:0}.hero{min-height:0}.bars{height:330px;padding:0 18px 36px}.bars i{min-height:0}
#top b{width:100%;padding:10px 0 0}#top nav{margin:0 -14px;overflow-x:auto;width:calc(100% + 28px)}#top nav a{flex:none;padding:0 12px}
.sw{grid-template-columns:1fr 1fr}.sw div:nth-child(even){padding-top:60px}.sw div:last-child{grid-column:1/-1}
.rule{grid-template-columns:1fr}.serv li:nth-child(n){margin:0}.cmp figure:first-child{margin-top:0}.shero>div:first-child{padding-bottom:0}.snav a:not(.btn){display:none}.steps li{grid-template-columns:minmax(0,110px) minmax(0,1fr)}.steps .num{font-size:38px}
.sl>div{--u:2.3cqw;aspect-ratio:auto;min-height:560px;grid-template-columns:minmax(0,1fr);padding:24px;gap:24px;font-size:16px}.ti i{height:30%;width:26%;right:36%}.ti i+i{right:6%;top:auto;bottom:15%}.sl .ti .b{align-self:start}.sl h2{font-size:36px}.sl h3{font-size:22px}.sl .num{font-size:110px}.sl .logo{font-size:19px}}
</style></head><body>
<header id="top"><b>Concept project: Counterweight is a fictional company</b><nav aria-label="Project"><a href="#brand">Brand</a><a href="#website">Website</a><a href="#presentation">Presentation</a></nav></header>
<main>

<section id="v-brand">
 <div class="hero"><div><h1>A lift only goes up because something else comes down</h1><p class="lead">Counterweight maintains lifts. Its whole identity is two equal blocks, one low and one high: the car and the weight that balances it.</p></div><div class="bars" aria-hidden="true"><i></i><i></i></div></div>
 <div class="band en"><div class="in"><div class="two"><h2>The mark is the mechanism</h2><p class="lead lo">Two bars, the same size, offset by half their height. Level them and they become a pause button. Keep them apart and they read as movement. It holds up on a van door or a 16-pixel browser tab.</p></div>
 <div class="rule"><figure><div style="background:var(--oxide)">@MARK_E@</div><figcaption>Enamel on Oxide, for uniforms and signs</figcaption></figure><figure><div>@MARK@</div><figcaption>Oxide on Primer, the everyday version</figcaption></figure><figure><div style="background:var(--galv)"><span class="logo" style="font-size:clamp(22px,2.4vw,32px)">@MARK@Counterweight</span></div><figcaption>With the name, on metal and equipment</figcaption></figure></div></div></div>
 <div class="sw">
 <div style="background:var(--primer)"><p>Machinery gets a coat of primer before anything else. A pink van also stands out in a trade full of blue and grey ones.</p><div style="display:block;padding:0"><h3>Primer</h3>#F4B9C4<br>Main ground</div></div>
 <div class="ox"><p>Reads clearly on Primer at @C1@ to 1.</p><div style="display:block;padding:0"><h3>Oxide</h3>#4B0F1C<br>All text</div></div>
 <div style="background:var(--brake);color:var(--enamel)"><p>One action per page.</p><div style="display:block;padding:0"><h3>Brake</h3>#D12E12<br>The one action</div></div>
 <div class="en"><p>Paper, forms and long reading.</p><div style="display:block;padding:0"><h3>Enamel</h3>#FFFDFB<br>Paper</div></div>
 <div class="gv"><p>Rails, doors, quiet areas.</p><div style="display:block;padding:0"><h3>Galv</h3>#C9CDD0<br>Machinery</div></div></div>
 <div class="band en" style="overflow:hidden"><div class="in"><div class="two"><h2>One typeface that can squeeze into a lift</h2><p class="lead lo">Archivo changes width. Numbers go narrow and tall, like a floor indicator. Reading text stays at its normal width. One font family keeps everything related and costs nothing to license.</p></div><div class="num spec" aria-label="Type sample: floors G, 1, 2, 3, 4">G1234</div></div></div>
 <div class="say"><div class="ox"><h3>We say</h3><ul><li>The left-hand lift is off from Tuesday 9am to Thursday 5pm.</li><li>The part arrives on Monday. We fit it on Tuesday.</li><li>We got this wrong. Here is what it costs to put right, and who pays.</li></ul></div><div class="no gv"><h3>We don’t say</h3><ul><li>We are pleased to announce essential upgrade works.</li><li>Your enquiry is important to us.</li><li>Works are ongoing and will complete in due course.</li></ul></div></div>
 <div class="band gv" style="padding-bottom:0"><div class="in"><div class="two"><h2>On the road</h2><p class="lead">The rule holds at any size: one block high, one block low. The van is painted Primer, with the mark at the back and the number to call beside it.</p></div>@VAN@</div></div>
</section>

<section id="v-website" hidden>
 <div style="padding:0 max(5vw,18px)"><div class="in"><div class="snav"><span class="logo">@MARK@Counterweight</span><a href="#what-we-do">What we do</a><a href="#breakdown">Breakdowns</a><a href="#reports">Reports</a></div>
 <div class="shero"><div><h1>Lift care for buildings that can’t just take the stairs</h1><p class="lead">We maintain, repair and replace lifts in flats, clinics and offices. You get a named engineer and a straight answer about what is wrong.</p><p style="margin-top:28px"><a class="btn" href="#quote">Ask for a survey</a></p><div class="call" role="group" aria-label="Send the lift to a floor" id="call"></div></div>@BUILDING@</div></div></div>
 <div class="band en" id="what-we-do"><div class="in"><h2>Three jobs, done properly</h2><ul class="serv" style="margin-top:20px"><li><span class="num">12</span><h3>Maintain</h3><p>Twelve planned visits a year. We check doors first, because that is the part people lean on, prop open and hit with bicycles.</p></li><li><span class="num">24</span><h3>Repair</h3><p>An engineer on call 24 hours a day. If someone is stuck inside, that call goes to the front.</p></li><li><span class="num">1</span><h3>Replace</h3><p>One project lead from survey to sign-off. We tell you when a repair is still the better buy.</p></li></ul></div></div>
 <div class="band ox" id="breakdown"><div class="in two"><div><h2>What happens when you call</h2><p class="lead">You should never have to ring back to ask where we are.</p></div><ul class="steps lo"><li><span class="num">First</span><p>You speak to a person who can see your lift’s service history.</p></li><li><span class="num">Next</span><p>You get a text with the engineer’s name and arrival time.</p></li><li><span class="num">On site</span><p>We make it safe, find the cause and tell you whether it can be fixed that day.</p></li><li><span class="num">After</span><p>You get a one-page report you can forward to residents.</p></li></ul></div></div>
 <div class="band gv" id="reports"><div class="in two"><div class="rep lo" style="padding-top:clamp(22px,3vw,40px)"><span class="logo">@MARK@Counterweight</span><h3 style="margin-top:34px;font-size:40px">The doors were closing on nothing</h3><dl><dt>Lift</dt><dd>Marlow Court, left-hand</dd><dt>Cause</dt><dd>A worn door motor was stopping early, so the lift thought something was in the way.</dd><dt>Today</dt><dd>We adjusted it. The lift is running.</dd><dt>Next</dt><dd>The motor needs replacing. We recommend doing it within six weeks.</dd></dl></div><div><h2>Reports you can read without an engineer</h2><p class="lead">Every visit ends with one page: what we found, what we did and what comes next. No fault codes unless you ask for them.</p></div></div></div>
 <div class="band" id="quote"><div class="in two"><div><h2>Tell us about the lift</h2><p class="lead">We’ll visit, look at it and write down what we would do. Then you decide.</p></div><form id="f" class="lo"><label>Your name<input id="f-name" autocomplete="name" required></label><label>Building address<input id="f-addr" autocomplete="street-address" required></label><label>Phone or email<input id="f-con" required></label><button class="btn" style="background:var(--oxide)">Request a survey</button><p id="f-msg" role="status" style="margin-top:16px"></p></form></div></div>
 <footer class="ox" style="padding:36px max(5vw,18px)"><div class="in" style="display:flex;flex-wrap:wrap;gap:20px 48px;align-items:end;justify-content:space-between"><span class="logo">@MARK_E@Counterweight</span><span>Breakdowns, day or night: 020 7946 0142</span><span>Sample content for a fictional company</span></div></footer>
</section>

<section id="v-presentation" hidden><div class="band en" style="padding-top:40px"><div class="in"><div style="display:flex;flex-wrap:wrap;gap:8px 40px;align-items:end;justify-content:space-between"><h2>A proposal built from the same two blocks</h2><p style="max-width:44ch">Eight slides for a property manager with four unreliable lifts. All figures are sample data.</p></div>
<div id="deck" tabindex="0" aria-label="Slides">
<article class="sl"><div class="ti"><i></i><i></i><h2 style="font-size:calc(10*var(--u))">Four lifts, one plan</h2><div class="b" style="grid-column:1;grid-row:2"><p>Proposal for Marlow Court<br>Prepared for the property manager</p><p class="logo" style="margin-top:2em">@MARK@Counterweight</p></div></div></article>
<article class="sl ox"><div><div class="b"><span class="num" style="font-size:calc(34*var(--u))">61</span></div><div><h2>days without a lift last year</h2><p>That is the total across all four lifts. Most of it was avoidable.</p></div></div></article>
<article class="sl en"><div><h2>More than half of that was waiting for parts</h2><div class="b" id="bars"></div></div></article>
<article class="sl gv"><div><div class="b"><h2>Keep the parts here, and most of the waiting goes</h2></div><ol><li><b>Parts on site</b>A locked cabinet with the six parts that fail most.</li><li><b>One named engineer</b>The same person each month, who knows the building.</li><li><b>Doors checked first</b>They cause most faults, so they get the most time.</li></ol></div></article>
<article class="sl"><div><h2>The first 90 days</h2><ol class="b"><li><b>Days 1 to 14</b>Survey all four lifts. Agree the parts list.</li><li><b>Days 15 to 45</b>Fit out the cabinet. Replace the left-hand door motor.</li><li><b>Days 46 to 90</b>Monthly visits begin. First review with you.</li></ol></div></article>
<article class="sl en"><div><div class="b"><h2>Year one costs £16,780</h2><p>After that it is £14,880 a year, unless you add a lift.</p></div><table><tr><td>Maintenance, per lift each month</td><td>£310</td></tr><tr><td>Four lifts, each month</td><td>£1,240</td></tr><tr><td>Four lifts, twelve months</td><td>£14,880</td></tr><tr><td>Parts cabinet, paid once</td><td>£1,900</td></tr><tr><td><b>Year one total</b></td><td>£16,780</td></tr></table></div></article>
<article class="sl ox"><div><h2>You’ll know before the residents do</h2><div class="b"><p>A text when an engineer is on the way, and another when they leave.</p><p>A one-page report after every visit, written so you can forward it.</p><p>A lobby notice for any planned work, ready to print.</p></div></div></article>
<article class="sl" style="background:var(--brake);color:var(--enamel)"><div><div class="b"><h2>Next step: let us look at the lifts</h2></div><div><p>The survey takes one morning. We need access to the motor room and last year’s fault log.</p><p><b>020 7946 0142</b></p><p class="logo" style="margin-top:2em">@MARK_E@Counterweight</p></div></div></article>
</div><div class="ctl"><button id="prev">Previous</button><button id="next">Next</button><span id="pos" aria-live="polite">1 of 8</span></div></div></div></section>
</main>
<script>{
const $=i=>document.getElementById(i),views=['brand','website','presentation'];
const show=()=>{const h=location.hash.slice(1),el=h&&!views.includes(h)&&$(h),v=views.includes(h)?h:el?'website':'brand';
 for(const n of views)$('v-'+n).hidden=n!==v;
 document.querySelectorAll('#top nav a').forEach(a=>a.hash==='#'+v?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 el?el.scrollIntoView():scrollTo(0,0)};
addEventListener('hashchange',show);
const names=['Café','Clinic','Office','Flat','Flat'],lab=['G','1','2','3','4'];
const go=f=>{$('car').style.transform=`translateY(${-f*110}px)`;$('cw').style.transform=`translateY(${f*110}px)`;
 [...$('call').querySelectorAll('button')].forEach((b,i)=>b.setAttribute('aria-pressed',i===f))};
$('call').innerHTML='<span>Send the lift to a floor and watch the weight</span>'+lab.map((l,i)=>`<button type="button" aria-label="Floor ${l}, ${names[i]}">${l}</button>`).join('');
[...$('call').querySelectorAll('button')].forEach((b,i)=>b.onclick=()=>go(i));go(3);
$('f').onsubmit=e=>{e.preventDefault();$('f-msg').textContent='This is a concept site, so nothing was sent.'};
$('bars').innerHTML=[['Parts',34],['An engineer',14],['The repair',8],['Sign-off',5]].map(([n,d],i)=>`<div class="bar"><span>${n}</span><i style="width:${d/34*100}%;${i?'':'background:var(--brake)'}">${d}</i></div>`).join('')+'<p style="margin-top:1.4em">Days lost to each cause, out of 61</p>';
const d=$('deck'),calm=matchMedia('(prefers-reduced-motion:reduce)');let cur=0,tm;
const lab2=()=>$('pos').textContent=`${cur+1} of 8`,to=n=>{cur=Math.max(0,Math.min(7,n));lab2();d.scrollTo({left:cur*(d.clientWidth+20),behavior:calm.matches?'auto':'smooth'})};
$('prev').onclick=()=>to(cur-1);$('next').onclick=()=>to(cur+1);
d.onscroll=()=>{clearTimeout(tm);tm=setTimeout(()=>{cur=Math.round(d.scrollLeft/(d.clientWidth+20));lab2()},160)};
d.onkeydown=e=>{const k={ArrowRight:1,ArrowLeft:-1}[e.key];if(k){e.preventDefault();to(cur+k)}};
show();
}</script></body></html>'''
O,P,B,E,G='#4B0F1C','#F4B9C4','#D12E12','#FFFDFB','#C9CDD0'
mark=lambda c:f'<svg viewBox="0 0 88 100" fill="{c}" aria-hidden="true"><path d="M0 34h40v66H0zM48 0h40v66H48z"/></svg>'
r=lambda x,y,w,h,c:f'<path fill="{c}" d="M{x} {y}h{w}v{h}h{-w}z"/>'
def man(x,y,c,hd=O):  # y = floor
    return f'<circle cx="{x}" cy="{y-66}" r="9" fill="{hd}"/><path fill="{c}" d="M{x-12} {y-30}v-14q0-11 12-11t12 11v14z"/><path fill="{O}" d="M{x-9} {y-30}h18v30h-7v-22h-4v22h-7z"/>'
b=[r(20,130,600,550,E),r(230,40,200,90,O),r(246,56,168,74,G)]
# sheave
b.append(f'<circle cx="331" cy="96" r="30" fill="{O}"/><circle cx="331" cy="96" r="20" fill="{P}"/><circle cx="331" cy="96" r="6" fill="{O}"/>')
b.append(r(255,130,150,550,G))
fl=[680-110*i for i in range(5)]
# alternate room colours
b+= [r(20,570,235,110,P),r(405,460,215,110,P),r(20,350,235,110,P),r(405,240,215,110,P),r(20,130,235,110,G),r(405,130,215,110,E)]
g=fl[0] # cafe
b+=[r(60,g-42,110,42,O),r(54,g-48,122,7,O),r(92,g-68,26,20,G),r(80,570,3,22,O),f'<path fill="{O}" d="M68 604q0-14 13.500-14t13.500 14z"/>',r(140,570,3,22,O),f'<path fill="{O}" d="M128 604q0-14 13.500-14t13.500 14z"/>',man(206,g,E),r(440,g-36,60,5,O),r(467,g-36,6,36,O),man(530,g,O),r(560,g-70,44,70,O),r(566,g-64,32,64,G)]
g=fl[1] # clinic
b+=[r(50,g-34,110,12,O),r(50,g-42,30,9,G),r(56,g-22,6,22,O),r(148,g-22,6,22,O),man(205,g,P),r(96,g-94,28,28,O),r(107,g-90,6,20,E),r(100,g-83,20,6,E),r(430,g-40,14,40,O),r(430,g-18,44,18,O),r(486,g-40,14,40,O),r(486,g-18,44,18,O),man(575,g,E)]
g=fl[2] # office
b+=[r(44,g-36,92,6,O),r(50,g-36,5,36,O),r(126,g-36,5,36,O),r(70,g-64,40,24,O),r(74,g-60,32,16,E),man(180,g,O),r(430,g-36,160,6,O),r(440,g-36,5,36,O),r(575,g-36,5,36,O),r(450,g-64,40,24,O),r(454,g-60,32,16,P),r(530,g-64,40,24,O),r(534,g-60,32,16,P)]
g=fl[3] # flat: sofa, lamp
b+=[r(60,g-32,120,24,P),r(60,g-56,120,26,O),r(50,g-42,14,34,O),r(176,g-42,14,34,O),r(218,g-74,4,74,O),f'<path fill="{O}" d="M204 {g-70}l8-22h16l8 22z"/>',r(440,g-80,70,50,O),r(446,g-74,58,38,G),r(430,g-14,90,14,O),man(565,g,E)]
g=fl[4] # flat: bookcase, plant, table
b+=[r(48,g-90,70,90,O)]+[r(53,g-85+i*29,60,24,G) for i in range(3)]+[r(56+i*9,g-83+29*(i%3),6,22,[O,P,E][i%3]) for i in range(6)]+[man(180,g,P),r(440,g-34,100,6,O),r(486,g-34,6,34,O),r(470,g-46,10,12,O),man(580,g,P)]
b+=[r(20,y,235,6,O)+r(405,y,215,6,O) for y in fl]+[r(14,124,612,8,O),r(14,130,8,556,O),r(618,130,8,556,O),r(252,130,5,556,O),r(403,130,5,556,O)]
# clipped moving parts
mv=f'<clipPath id="sh"><path d="M257 100h146v580H257z"/></clipPath><g clip-path="url(#sh)"><g id="car"><path fill="{O}" d="M300 -460h4v1046h-4z"/>{r(264,584,76,94,O)}{r(270,592,64,80,E)}{man(290,672,O)}{man(318,672,P)}</g><g id="cw"><path fill="{O}" d="M372 -600h4v740h-4z"/>{r(356,140,38,94,O)}{"".join(r(360,150+i*16,30,3,P) for i in range(5))}</g></g>'
bld=f'<svg viewBox="0 30 640 660" role="img" aria-label="Cutaway of a five-storey building. The lift car and its counterweight move in opposite directions.">{"".join(b)}{mv}{r(0,680,640,10,O)}</svg>'
van=f'''<svg viewBox="0 0 1240 470" style="margin-top:40px;width:100%" role="img" aria-label="Counterweight van, pink and white with the two-bar mark">
{r(0,420,1240,50,O)}<path fill="{P}" d="M170 70h640q60 0 95 40l75 96 90 26q30 10 30 44v114H170z"/><path fill="{E}" d="M170 340h930v50H170z"/>
<path fill="{O}" d="M800 108h62q22 0 36 18l66 84H800z"/><path fill="{G}" d="M812 120h44q18 0 28 14l12 16-40 48h-44z"/>{r(778,96,4,270,G)}{r(806,236,40,8,O)}{r(1070,262,30,24,E)}{r(170,250,16,50,O)}
<path fill="{O}" d="M230 168h52v132h-52zM294 102h52v132h-52z"/>
<text x="380" y="180" font-size="60" font-weight="700" fill="{O}" textLength="370" lengthAdjust="spacingAndGlyphs">Counterweight</text><text x="380" y="286" font-size="74" font-weight="800" fill="{O}" style="font-stretch:62%">020 7946 0142</text>
{"".join(f'<circle cx="{x}" cy="382" r="58" fill="{O}"/><circle cx="{x}" cy="382" r="30" fill="{G}"/><circle cx="{x}" cy="382" r="10" fill="{O}"/>' for x in (330,950))}</svg>'''
def L(h):
    f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    a=[f(int(h[i:i+2],16)/255) for i in(1,3,5)];return .2126*a[0]+.7152*a[1]+.0722*a[2]
def C(a,b):
    x,y=sorted((L(a),L(b)));return (y+.05)/(x+.05)
print('contrast O/P %.1f E/B %.1f O/G %.1f B/P %.1f'%(C(O,P),C(E,B),C(O,G),C(B,P)))
for k,v in {'@MARK_E@':mark(E),'@MARK@':mark(O),'@VAN@':van,'@BUILDING@':bld,'@C1@':'%.1f'%C(O,P)}.items(): html=html.replace(k,v)
open(R+'/site/index.html','w').write(html)
