from pathlib import Path as P
import re,json,html,datetime,os
from urllib.parse import urlsplit
os.chdir(P(__file__).resolve().parent.parent)
e=lambda t:html.escape(str(t),quote=True)
base=('https' if P('_desk/secure').exists() else 'http')+'://wirelark.gumloft.cc/'
front=P('_desk/front').read_text();tag='The world of AI, in one place.'
links={'replay':'Replay','archive':'Archive','map':'World map','arena':'Model Arena','funding':'Funding','feed':'My feed','weekly':'Weekly','listen':'Listen'}
bar='<div class="rail"><strong>'+tag+'</strong>'+''.join(f'<a href="{k}.html">{v}</a>' for k,v in links.items())+'</div>'
css=''' .rail{display:flex;flex-wrap:wrap;gap:12px 21px;align-items:center;font:bold 14px Arial;padding:16px 0;border-bottom:1px solid var(--ink)}.rail strong{margin-right:auto}.rail a{text-decoration:none}.rail a:first-of-type,.rail a:hover{color:var(--blue);text-decoration:underline}.pulse{padding:14px 0;border-bottom:1px solid var(--line);font:16px/1.5 Georgia}.pulse b{font:bold 12px Arial;letter-spacing:1px;margin-right:14px;color:var(--blue)}@media(max-width:740px){.rail{gap:12px 16px}.rail strong{width:100%}}'''
style='''*{box-sizing:border-box}body{--ink:#13151a;--line:#c9c9c4;--blue:#233ee3;--paper:#f8f7f2;background:var(--paper);color:var(--ink);max-width:1120px;width:92%;margin:auto;font:17px/1.5 Arial;overflow-wrap:anywhere}body.dark{--ink:#faf9f2;--paper:#13151a;--line:#41434c;--blue:#98afff;color-scheme:dark}a{color:inherit;text-underline-offset:4px}a:hover{color:var(--blue)}header,footer,.row{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:18px 0;border-bottom:2px solid}footer{margin-top:60px;border-top:2px solid;border-bottom:none;font-size:14px}.logo{font:bold 38px Arial;letter-spacing:-2px;text-decoration:none}.logo svg{width:42px;fill:var(--blue);vertical-align:middle;margin-right:7px}h1,h2,.title{font:normal clamp(38px,6vw,78px)/1.02 Georgia;letter-spacing:-.045em;margin:28px 0 20px;max-width:22em;text-wrap:balance}h2,.title{font-size:clamp(26px,3vw,40px);margin:18px 0}p{max-width:66ch}small,.k{color:var(--blue);font:bold 12px/1.5 Arial;letter-spacing:.08em;text-transform:uppercase}.k{margin-top:34px}.copy{max-width:690px;margin:30px auto;font:22px/1.55 Georgia}.copy a{font:16px Arial}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,295px),1fr));gap:22px;margin-top:22px}.tile{display:block;text-decoration:none;border-top:1px solid var(--line);padding:14px 0}.tile span{display:block}.art{width:100%;height:clamp(180px,30vw,345px);display:block;margin:12px 0}.tile canvas{height:150px}input,select,button,.action{max-width:100%;padding:11px 14px;border:1px solid var(--line);background:var(--paper);color:inherit;border-radius:22px;font:bold 15px Arial;margin:4px 2px;cursor:pointer}button:hover,button[aria-pressed=true],.action{background:var(--ink);color:var(--paper);text-decoration:none}input[type=range]{width:100%;accent-color:var(--blue)}.split{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}.split>*{min-width:0}.stage{padding:18px 0;border-block:1px solid var(--line);margin:24px 0}.map{position:relative;background:#142039 url(land.svg) center/contain no-repeat;aspect-ratio:2}.map a{position:absolute;transform:translate(-50%,-50%);background:#ff6036;border:2px solid white;color:#13151a;text-align:center;border-radius:50%;font:bold 13px/25px Arial;width:29px;text-decoration:none}.map a:hover,.map a:focus{z-index:2;background:#fcbd36}.meter{height:15px;background:#ff7047}.grid:empty:after{content:'No matches. Try another date or topic.'}@media(max-width:700px){.split{grid-template-columns:1fr;gap:0}.map a{width:21px;font-size:11px;line-height:17px}.copy{font-size:20px}}'''+css
P('desk.css').write_text(style)
art=front[front.index('const colors='):front.index('stories.forEach',front.index('const colors='))]+'''function paint(root=document){root.querySelectorAll('canvas[data-i]').forEach(c=>{let i=+c.dataset.i;'''+front[front.index('let g=c.getContext'):front.index(';show()',front.index('let g=c.getContext'))]+'''}paint();'''
P('art.js').write_text(art)
logo=re.search('<a class=logo.*?</a>',front)[0];pages=['','ai-models-explained.html'];rss='<link rel="alternate" type="application/rss+xml" title="Wirelark" href="rss.xml">'
def page(key,title,body,desc='',section='World desk',js=''):
 path=key+'.html';pages.append(path);desc=desc or title+' — Explore the Wirelark global AI archive with original source links.'
 P(path).write_text(f'''<!doctype html><html lang="en-AU"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{e(title)} | Wirelark</title><link rel=canonical href="{base}{path}"><meta name=description content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:url" content="{base}{path}">{rss}<link rel=stylesheet href="desk.css"><body><header>{logo}<button id="theme">Contrast ◐</button></header>{bar}<main><div class=k>{e(section)}</div><h1>{e(title)}</h1>{body}</main><footer><a href="./">← World desk</a><a href="ai-models-explained.html">Field guide</a><a href="rss.xml">RSS</a>Wirelark · Melbourne</footer><script src="art.js"></script><script src="desk.js"></script><script>{js}</script></body></html>''')
rows=[];slugs='research-time ai-oversight france-weather data-centres contestability deepseek-r1 newspaper-navigator masakhaner whisper alphafold eu-ai-act transformer alphago bert resnet'.split()
dates='2026-12-15 2026-12-17 2026-12-14 2025 2024 2025-01-22 2020 2021-03-22 2022-09-21 2024-10-09 2024-08-01 2017-06-12 2016-03 2018-10-11 2015-12-10'.split()
org=['Google','European Union','Météo-France','IEA','Australian Government','DeepSeek','Library of Congress','Masakhane','OpenAI','Google DeepMind','European Union','Google','Google DeepMind','Google','Microsoft']
for i,a in enumerate(re.findall('<article>(.*?)</article>',front)):
 get=lambda pat:html.unescape(re.search(pat,a)[1]);rows.append(dict(id=slugs[i],title=get('<h.>(.*?)</h'),topic=get('<b>(.*?)</b>'),place=get('/ (.*?) ·'),date=dates[i],source=get('href="(.*?)"'),text='\n'.join(map(html.unescape,re.findall('<p>(.*?)</p>',a))),company=org[i],i=i))
assert len(rows)==15
news=json.loads(P('_desk/news.json').read_text())
for n,r in enumerate(news):
 assert re.fullmatch('[a-z0-9-]+',r['id']) and urlsplit(r['source']).scheme=='https' and urlsplit(r['source']).hostname
 datetime.date.fromisoformat(r['date']);r['i']=1+sum(map(ord,r['id']))%14;rows.append(r)
deals=json.loads(P('_desk/deals.json').read_text())
for d,c,label,amt,val,src in deals:
 rows.append(dict(id=c.lower()+'-'+d,title=f'{c} raises ${amt} billion',topic='Funding',place='United States',date=d,source=src,text=f'{label} · {c} reported a post-money valuation of US${val} billion. That figure is the value assigned to the whole company after the investment, not the amount it received. The new funding represented about {100*amt/val:.1f}% of that valuation.',company=c,i=1+int(d[-2:])%14))
rows.append(dict(id='gpt-41-launch',title='Three sizes, one context window: GPT-4.1 arrives',topic='Models',place='United States',date='2025-04-14',source='https://openai.com/index/gpt-4-1/',text='OpenAI introduced GPT-4.1, mini and nano with support for up to a million tokens each. At launch, processing a million uncached input tokens cost $2 with the full model and ten cents with nano. Output was billed separately.',company='OpenAI',i=4))
rows.sort(key=lambda r:r['date'],reverse=True);assert len(set(r['id'] for r in rows))==len(rows)
def url(r):return 'story-'+r['id']+'.html'
def canvas(r):return f'<canvas aria-hidden=true class=art data-i="{r["i"]}"></canvas>'
def tile(r):return f'''<a class=tile href="{url(r)}" data-topic="{e(r['topic'])}" data-date="{r['date']}" data-place="{e(r['place'])}" data-company="{e(r['company'])}">{canvas(r)}<small>{r['date']} · {e(r['place'])} / {e(r['topic'])}</small><span class=title>{e(r['title'])}</span></a>'''
def grid(rs):return '<div class=grid>'+''.join(map(tile,rs))+'</div>'
lead=rows[0]
front=front.replace('</head>','<style>'+css+'</style>'+rss+'</head>').replace('</header>','</header>'+bar).replace('Wirelark | Global AI News, Research and Policy','Wirelark — '+tag)
editions=sorted({r['edition'] for r in news if r.get('edition')},reverse=True)
if editions:
 nav=' · '.join(f'<a href="edition-{d}.html">{datetime.date.fromisoformat(d):%d %b %Y}</a>' for d in editions[:7])
 for d in editions:
  batch=[r for r in news if r.get('edition')==d]
  page('edition-'+d,f'AI briefing · {datetime.date.fromisoformat(d):%d %B %Y}', '<p>Melbourne edition including updates. Story dates follow the original sources.</p>'+grid(batch)+'<h2>More editions</h2>'+nav,batch[0]['title']+' — '+str(len(batch))+' stories from the Wirelark World Desk.',section='Daily briefing')
# Match the edition page exactly: source dates may be earlier than the Melbourne issue.
latest=[r for r in news if editions and r.get('edition')==editions[0]]
archive=[next(r for r in rows if r['id']==key) for key in slugs]
if not latest:
 latest=sorted(news,key=lambda r:r['date'],reverse=True)[:9] or archive[:3]
 archive=[r for r in archive if r not in latest]
regions={
 'Asia':'China|Taiwan|Singapore|India|Japan|South Korea|Indonesia|Thailand|Vietnam|United Arab Emirates|Malaysia|Israel',
 'North America':'United States|Canada', 'Latin America':'Brazil|Chile|Uruguay',
 'Europe':'UK|France|Germany|Austria|Portugal|Netherlands|Italy|Europe', 'Australia':'Australia',
 'Africa':'Africa|Kenya|Nigeria|South Africa|Egypt'}
by_place={p:k for k,v in regions.items() for p in v.split('|')}
def areas(r):return [by_place.get(p,p if p!='Research' else 'Global') for p in r['place'].split(' & ')]
def card(r,new=False,hero=False):
 h='h1' if hero else 'h2'
 stamp=datetime.date.fromisoformat(r['date']).strftime('%d %b %Y') if len(r['date'])==10 else r['date']
 text=r['text'].splitlines()[0]
 if new and not hero:
  # Brief teasers keep the two side stories compact.
  text=re.split(r'(?<=[.!?]) +(?=[A-Z])',text,maxsplit=1)[0]
 attrs=' data-latest' if new else ''
 return (f'<article{attrs} data-art="{r["i"]}" data-regions="{e("|".join(areas(r)))}" data-company="{e(r["company"])}" data-source="{e(r["source"])}">'
         f'<b>{e(r["topic"])}</b> <small>/ {e(r["place"])} · {e(stamp)}</small>'
         f'<{h}><a href="{url(r)}">{e(r["title"])}</a></{h}><p>{e(text)}</p>'
         f'<a href="{url(r)}" aria-label="Read: {e(r["title"])}">Read story →</a></article>')
visible=latest+archive
topics=list(dict.fromkeys(r['topic'] for r in visible))
choices=sorted({k for r in visible for k in areas(r)})
front=front.replace('<!-- topics -->',''.join(f'<button>{e(k)}</button>' for k in topics)).replace('<!-- regions -->',''.join(f'<option>{e(k)}</option>' for k in choices))
label='Selected stories';briefings=''
if editions:
 label=f'<a href="edition-{editions[0]}.html">Latest edition · {datetime.date.fromisoformat(editions[0]):%d %b %Y} ↗</a>'
 briefings='<div class=pulse><b>Daily briefings</b>'+nav+'</div>'
front=front.replace('<!-- edition -->',label)
collection='<div id=collection><main id=desk>'+''.join(card(r,True,i==0) for i,r in enumerate(latest[:3]))+'</main>'
if len(latest)>3:
 collection+='<section id=more aria-label="More from this edition">'+''.join(card(r,True) for r in latest[3:])+'</section>'
collection+=briefings+'<div class=bar><strong>From the archive</strong><a href="archive.html">All stories →</a></div><section id=library>'+''.join(map(card,archive))+'</section></div>'
front=front[:front.index('<div id=collection>')]+collection+front[front.index('<p hidden id=empty>'):]
assert front.count('<article data-latest ')==len(latest) and all(f'href="{url(r)}"' in collection for r in latest)
P('index.html').write_text(front.replace('http://wirelark.gumloft.cc/',base))
player='<button id=play>▶ Listen</button><button id=stop>■ Stop</button><span id=note role=status></span>'
def citation(r):return f'''<a href="{e(r['source'])}">Source · {e(urlsplit(r['source']).hostname)} ↗</a>'''
def slug(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
places={'United States':(-100,38),'France':(2,46),'Australia':(134,-25),'Singapore':(104,1),'South Korea':(128,36),'China':(103,34),'UK':(-4,55),'Africa':(20,4),'Europe':(24,56),'India':(79,20),'Japan':(140,46),'Brazil':(-50,-10),'Canada':(-111,57),'Germany':(11,51),'United Arab Emirates':(54,24),'Indonesia':(119,-5),'South Africa':(25,-30)}
places.update({'Taiwan':(121,24),'Chile':(-71,-32),'Kenya':(37,0),'Austria':(15,48),'Vietnam':(106,17),'Nigeria':(8,10),'Thailand':(100.5,13.75),'Portugal':(-8,39.5),'Netherlands':(5.3,52.1),'Malaysia':(102,4),'Israel':(35,31.5),'Egypt':(30,26),'Italy':(12.5,42),'Uruguay':(-56,-33)})
def groups(r):return r['place'].split(' & ')
for r in rows:
 related=[a for a in rows if a!=r and (a['topic']==r['topic'] or a['company']==r['company'])][:3] or [a for a in rows if a!=r][:3]
 body=canvas(r)+'<div class=copy>'+player+'<div id=script>'+''.join('<p>'+e(t)+'</p>' for t in r['text'].splitlines())+'</div>'+citation(r)+f'''<p><a href="org-{slug(r['company'])}.html">Explore {e(r['company'])}</a> · <a href="replay.html#{r['id']}">Replay this moment →</a></p></div><h2>Read next</h2>'''+grid(related)
 page('story-'+r['id'],r['title'],body,r['text'][:160],r['date']+' / '+r['place']+' · '+r['topic'])
for col,prefix in [('company','org'),('place','place')]:
 for name in sorted(set(v for r in rows for v in (groups(r) if col=='place' else [r[col]]))):
  if not slug(name):continue
  matches=[r for r in rows if name in (groups(r) if col=='place' else [r[col]])];page(prefix+'-'+slug(name),name+' · AI coverage','<p>'+e(matches[0]['text'].split('.')[0])+'.</p>'+grid(matches),section='Country & region' if col=='place' else 'Organisations')
options=lambda vals:''.join(f'<option>{e(v)}</option>' for v in sorted(set(vals)))
page('archive','The archive','''<input id=search type=search placeholder="Search the archive" aria-label="Search the archive"><select aria-label="Year" id=year><option value="">All years</option>'''+options(r['date'][:4] for r in rows)+'</select> <a href="rss.xml">RSS ↗</a><p role=status id=result></p>'+grid(rows),js='''function filter(){let n=0;all('.tile').forEach(t=>{t.style.display=t.dataset.date.startsWith(one('#year').value)&&(t.innerText+t.dataset.company).toLowerCase().includes(one('#search').value.toLowerCase())?'block':'none';if(t.style.display==='block')n++});one('#result').textContent=n+' stories'}one('#year').onchange=one('#search').oninput=filter;filter()'''.replace('t.innerText','t.textContent'))
page('feed','My Wirelark','<p>Pick topics to keep. Your choices stay in this browser. Clear them to see everything.</p>'+''.join('<button class=pick>'+e(t)+'</button>' for t in sorted(set(r['topic'] for r in rows)))+'<p id=total role=status></p>'+grid(rows),js='''let saved=new Set(JSON.parse(pref('mytopics')||'[]'));function apply(){let n=0;all('.pick').forEach(b=>b.ariaPressed=String(saved.has(b.textContent)));all('.tile').forEach(t=>{let ok=!saved.size||saved.has(t.dataset.topic);t.style.display=ok?'block':'none';if(ok)n++});one('#total').textContent=n+' stories'}all('.pick').forEach(b=>b.onclick=()=>{let t=b.textContent;saved.has(t)?saved.delete(t):saved.add(t);pref('mytopics',JSON.stringify([...saved]));apply()});apply()''')
points='';legend='';count=0
for place,(x,y) in places.items():
 if any(place in groups(r) for r in rows):
  count+=1;href='place-'+slug(place)+'.html';points+=f'<a href="{href}" aria-label="{place}" title="{place}" style="left:{(x+180)/3.6}%;top:{(90-y)/1.8}%">{count}</a>';legend+=f'<a href="{href}">{count} · {place}</a> '
page('map','Around the world','<p>Choose a marker or a name to open a country or regional desk. Locations are approximate.</p><div class=map>'+points+'</div><div class=row>'+legend+'</div><p>Land outlines: Natural Earth · public domain</p><h2>Organisations</h2><div class=row>'+''.join(f'<a href="org-{slug(v)}.html">{e(v)}</a>' for v in sorted(set(r['company'] for r in rows)))+'</div><h2>Across borders</h2>'+grid([r for r in rows if not set(groups(r))&set(places)]))
seq=rows[::-1];data=json.dumps(seq,ensure_ascii=False).replace('<','\\u003c')
page('replay','Wirelark Replay','''<p>Travel through the AI archive. Drag the timeline, choose a date or step through one story at a time. Dates follow the source; some milestones have only a year or month.</p><div class=row><button id=back>← Previous</button><input id=day type=date aria-label="Find a date"><button id=forward>Next →</button></div><input id=slider aria-label="Timeline" type=range min=0 max="'''+str(len(seq)-1)+'''"><div id=status role=status></div><div class="stage split"><div id=picture></div><div><small id=stamp></small><h2 id=headline></h2><p id=summary></p><a class=action id=open>Read story →</a> <a id=original>Source ↗</a></div></div><div class=row id=years></div><h2>On this date</h2><div id=same></div>''',section='Interactive timeline / 01',js='const items='+data+''';let slider=one('#slider'),day=one('#day');function go(i,msg=''){i=Math.max(0,Math.min(items.length-1,i));slider.value=i;let r=items[i];one('#status').textContent=msg+(i+1)+' / '+items.length;day.value=r.date.length===10?r.date:'';one('#picture').innerHTML='<canvas class=art data-i="'+r.i+'"></canvas>';paint(one('#picture'));one('#stamp').textContent=r.date+' · '+r.place+' / '+r.topic;one('#headline').textContent=r.title;one('#summary').textContent=r.text.split('\\n')[0];one('#open').href='story-'+r.id+'.html';one('#original').href=r.source;one('#back').disabled=i===0;one('#forward').disabled=i===items.length-1;history.replaceState(null,'','#'+r.id);one('#same').replaceChildren();items.forEach((v,j)=>{if(v.date===r.date){let b=document.createElement('button');b.textContent=v.title;b.onclick=()=>go(j);one('#same').append(b)}})}
slider.oninput=()=>go(+slider.value);one('#back').onclick=()=>go(+slider.value-1);one('#forward').onclick=()=>go(+slider.value+1);day.onchange=()=>{if(!day.value)return;let j=items.findIndex(v=>v.date===day.value);if(j>=0)return go(j);let k=items.findLastIndex(v=>v.date.length===10&&v.date<day.value);go(k<0?items.findIndex(v=>v.date.length===10):k,'No exact entry. Showing '+(k<0?'first dated story':'previous dated story')+' · ')};items.forEach((v,i)=>{let y=v.date.slice(0,4);if(i&&items[i-1].date.startsWith(y))return;let b=document.createElement('button');b.textContent=y;b.onclick=()=>go(i);one('#years').append(b)});let j=items.findIndex(v=>v.id===location.hash.slice(1));go(j<0?items.length-1:j)''')
page('arena','Model Arena','''<p>GPT-4.1 at launch · 14 April 2025. All three models handled up to one million tokens of context. Compare the cost of the same request against OpenAI’s reported MMLU knowledge test scores.</p><div class=stage><label>Input tokens <input id=ins type=number min=0 max=1000000 value=100000></label> <label>Output tokens <input id=outs type=number min=0 max=32768 value=10000></label></div><div class=grid>'''+''.join(f'<div class=tile><small>GPT-4.1 {name}</small><h2>{score}%</h2><div class=meter style="width:{score}%"></div><p>US${cost:.2f} in / ${cost*4:.2f} out per million tokens</p><strong class=quote data-cost="{cost}" aria-live=polite></strong></div>' for name,cost,score in [('Standard',2,90.2),('Mini',.4,87.5),('Nano',.1,80.1)])+'''</div><p>Historical API rates, not live quotes. No caching or batch discounts. MMLU tests multiple-choice knowledge, not performance on your workload.</p><a href="https://openai.com/index/gpt-4-1/">OpenAI pricing & benchmark tables ↗</a>''',js='''function recalc(){let a=one('#ins'),b=one('#outs');all('.quote').forEach(t=>t.textContent=a.value&&b.value&&a.checkValidity()&&b.checkValidity()?'Estimate · US$'+((+a.value+4*b.value)*t.dataset.cost/1e6).toFixed(5):'Check token counts')}one('#ins').oninput=one('#outs').oninput=recalc;recalc()''')
page('funding','Funding tracker','<p>Selected company announcements, in US dollars. Bars show capital raised, not company valuations. This is a historical sample, not a market total.</p><select id=company aria-label="Company"><option value="">All companies</option>'+options(x[1] for x in deals)+'</select><strong id=sum role=status></strong>'+''.join(f'<div class=tile data-name="{e(c)}" data-amt="{amt}"><small>{d} / {e(label)}</small><h2>{e(c)} · ${amt}B</h2><div class=meter style="width:{100*amt/max(x[3] for x in deals)}%"></div><p>${val}B post-money valuation · <a href="{e(src)}">Announcement ↗</a></p></div>' for d,c,label,amt,val,src in deals),js='''function calc(){let sum=0;all('.tile').forEach(t=>{let ok=!one('#company').value||t.dataset.name===one('#company').value;t.style.display=ok?'block':'none';if(ok)sum+=+t.dataset.amt});one('#sum').textContent=' Selected · $'+sum.toFixed(2)+'B'}one('#company').onchange=calc;calc()''')
from datetime import date,timedelta
end=date.fromisoformat(lead['date']);start=end-timedelta(days=6);week=[r for r in rows if r['date']>=start.isoformat()];period=f'{start} — {end}'
page('listen','The spoken briefing',player+'<p>Uses your browser’s voice. Transcript below.</p><div id=script>'+''.join('<h2>'+e(r['title'])+'</h2><p>'+e(r['text'])+'</p>' for r in week[:5])+'</div>'+grid(week[:5]),section=period)
page('weekly','Wirelark Weekly','<p>Seven days ending with our latest source. Read the edition here or follow the weekly RSS feed in your reader.</p><a href="weekly.xml">Weekly RSS ↗</a> · <a href="listen.html">Listen →</a>'+''.join(f'<section class=stage><small>{r["date"]} / {e(r["topic"])}</small><h2><a href="{url(r)}">{e(r["title"])}</a></h2><p>{e(r["text"].splitlines()[0])}</p>{citation(r)}</section>' for r in week),section=period)
def feed(path,items):
 P(path).write_text('<rss version="2.0"><channel><title>Wirelark'+(' Weekly' if path=='weekly.xml' else '')+'</title><link>'+base+'</link><description>'+tag+'</description>'+''.join(f'<item><title>{e(t)}</title><link>{base}{u}</link><guid isPermaLink="false">{e(g)}</guid><description>{e(desc)}</description></item>' for t,u,g,desc in items)+'</channel></rss>')
feed('rss.xml',[(r['title'],url(r),r['id'],r['text']) for r in rows[:60]])
feed('weekly.xml',[('Wirelark Weekly · '+period,'weekly.html','week-'+str(end.isocalendar()[:2]),' • '.join(r['title'] for r in week))])
P('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n');P('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+p+'</loc></url>' for p in pages)+'</urlset>')
p=P('ai-models-explained.html');p.write_text(p.read_text().replace('http://wirelark.gumloft.cc/',base))
import xml.etree.ElementTree as ET
for p in P('.').glob('*.xml'):ET.parse(p)
for p in P('.').glob('*.html'):
 for ref in re.findall('href="([^"#:]+[.]html)"',p.read_text()):assert P(ref).exists(),(p,ref)
print(len(pages),'pages',len(rows),'stories')
