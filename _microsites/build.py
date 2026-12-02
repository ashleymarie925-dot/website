import os, json, html, re, datetime
OUT='/home/claude/microsites/sites'
TODAY='2026-12-01'
PHONE='925-550-9733'; SMS='sms:+19255509733'; TEL='tel:+19255509733'
CAL='https://calendly.com/ashleymariemortgageadvisor/30min'
APPLY='https://app.crosscountrymortgage.com/#/signup?referrerId=ashley.gurevich%40ccm.com'
MAIN='https://ashleymariegurevich.com'
REVIEWS_URL='https://www.experience.com/reviews/ashley-gurevich-454089'
E=lambda s: html.escape(s, quote=True)

REVIEWS=[
 ("As first-time homebuyers, we had a lot of questions and weren't always sure what to expect, but she was there for us every step of the way... Because of her, we're now homeowners, and that's something we'll never forget.","First-time buyers"),
 ("My very experienced real estate agent was shocked when I told her how quickly Ashley could close the loan. Ashley exceeded the promises that were made.","Buyer"),
 ("I've worked with Ashley on numerous transactions over the years, and she has consistently delivered when other lenders couldn't. Bank statement loans, bridge loans, investor financing, or a complex file, she gets it done.","Real estate agent"),
 ("Right from the first call, Ashley took the time to explain the technicalities of different loan offers and empowered me to make an educated decision, rather than try to sell me on a certain path.","Buyer"),
 ("She calmly guided us through a few heart attacks during a quick escrow process... and the end result was us ending up with an adorable house in our dream location, for an amazing deal!!!","Buyers"),
 ("Doesn't pressure and only focuses her energy in educating and setting up a plan that works for the customer. A gem in the industry.","Buyer"),
 ("I first reached out to her about a year before purchasing my home... As a first-time homebuyer, I had countless questions, but not once did I feel like I was bothering her.","First-time buyer"),
]

CSS='''
:root{--bg:#0e0e11;--card:#17171c;--line:#2a2a31;--text:#f2efe8;--muted:#b4afa4;--gold:#D2A94E;--green:#3f7f62}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--gold)}img{max-width:100%}
.wrap{max-width:1080px;margin:0 auto;padding:0 22px}
header.top{position:sticky;top:0;z-index:20;background:rgba(14,14,17,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:12px 22px}
.brand{font-family:'Playfair Display',Georgia,serif;font-size:19px;color:var(--text);text-decoration:none;line-height:1.2}
.brand small{display:block;font-family:Inter,sans-serif;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
nav.links{display:flex;gap:18px;flex-wrap:wrap}nav.links a{color:var(--muted);text-decoration:none;font-size:15px}nav.links a:hover,nav.links a.on{color:var(--text)}
.btn{display:inline-block;padding:13px 22px;border:1px solid var(--gold);color:var(--gold);text-decoration:none;font-weight:600;font-size:15px;letter-spacing:.02em}
.btn.solid{background:var(--gold);color:#121212}.btn+.btn{margin-left:10px}
.hero{padding:70px 0 46px;border-bottom:1px solid var(--line);background:radial-gradient(900px 400px at 85% -10%,rgba(63,127,98,.28),transparent),radial-gradient(700px 300px at 0% 0%,rgba(210,169,78,.12),transparent)}
.eyebrow{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);font-weight:600}
h1,h2,h3{font-family:'Playfair Display',Georgia,serif;font-weight:700;line-height:1.15;margin:0 0 14px}
h1{font-size:clamp(34px,5.4vw,58px);margin-top:12px}h1 em,h2 em{font-style:italic;color:var(--gold)}
h2{font-size:clamp(26px,3.4vw,38px)}h3{font-size:22px}
.dek{font-size:19px;color:var(--muted);max-width:720px}
section{padding:54px 0;border-bottom:1px solid var(--line)}
.answer{border-left:3px solid var(--gold);background:var(--card);padding:20px 22px;margin:26px 0 0;max-width:820px}
.answer .lbl{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);font-weight:700;margin-bottom:6px}
.answer p{margin:0}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.card{background:var(--card);border:1px solid var(--line);padding:22px}a.card{display:block;color:inherit;text-decoration:none}a.card:hover{border-color:var(--gold)}.prose{max-width:720px}.prose p{margin:0 0 16px}.prose h2{margin:28px 0 12px}
.card h3{font-size:20px;margin-bottom:8px}.card p{margin:0;color:var(--muted)}
.card a.more{display:inline-block;margin-top:12px;font-weight:600;text-decoration:none}
.you li{margin:0 0 10px}.you{padding-left:20px}
ol.steps{counter-reset:s;list-style:none;padding:0;display:grid;gap:14px}
ol.steps li{counter-increment:s;background:var(--card);border:1px solid var(--line);padding:18px 18px 18px 64px;position:relative}
ol.steps li:before{content:counter(s);position:absolute;left:18px;top:16px;width:32px;height:32px;border:1px solid var(--gold);color:var(--gold);display:grid;place-items:center;font-weight:700}
.stats{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.stat{background:var(--card);border:1px solid var(--line);padding:18px}.stat .n{font-family:'Playfair Display',serif;font-size:30px;color:var(--gold)}.stat .l{color:var(--muted);font-size:14px}
.src{font-size:13px;color:var(--muted);margin-top:12px}
blockquote.rv{margin:0;background:var(--card);border:1px solid var(--line);padding:20px}
blockquote.rv p{margin:0 0 10px;font-style:italic}blockquote.rv cite{font-style:normal;color:var(--gold);font-size:14px}
.stars{color:var(--gold);letter-spacing:2px}
details{background:var(--card);border:1px solid var(--line);padding:16px 18px;margin:0 0 10px}
summary{cursor:pointer;font-weight:600}details p{color:var(--muted);margin:10px 0 0}
.calc{background:var(--card);border:1px solid var(--gold);padding:24px;max-width:720px}
.calc label{display:block;font-size:14px;color:var(--muted);margin:10px 0 4px}
.calc input{width:100%;padding:12px;background:#0f0f12;border:1px solid #33333a;color:var(--text);font-size:16px;font-family:inherit}
.calc .row{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
.calc .out{margin-top:18px;font-size:18px}.calc .out b{font-family:'Playfair Display',serif;font-size:32px;color:var(--gold)}
.calc .fine{font-size:12px;color:var(--muted);margin-top:10px}
.cta{text-align:center;background:linear-gradient(180deg,rgba(63,127,98,.18),transparent)}
.cta p{color:var(--muted);max-width:640px;margin:0 auto 22px}
article.post{max-width:760px}article.post h2{margin-top:36px;font-size:30px}article.post p,article.post li{color:#ddd8cd}
.crumbs{font-size:14px;color:var(--muted);padding-top:18px}.crumbs a{color:var(--muted)}
.who{display:flex;gap:16px;align-items:center;margin-top:24px}.who img{width:64px;height:64px;border-radius:50%;object-fit:cover;border:2px solid var(--gold)}
.who div{font-size:14px;color:var(--muted)}.who b{color:var(--text)}
footer{padding:40px 0 90px;font-size:13px;color:var(--muted)}footer a{color:var(--muted)}
.sticky{position:fixed;left:0;right:0;bottom:0;display:none;gap:8px;padding:10px;background:rgba(14,14,17,.96);border-top:1px solid var(--line);z-index:30}
.sticky a{flex:1;text-align:center;padding:12px;font-weight:700;text-decoration:none;border:1px solid var(--gold);color:var(--gold)}.sticky a.solid{background:var(--gold);color:#121212}
@media(max-width:760px){nav.links{display:none}header.top .btn{display:none}.sticky{display:flex}.btn+.btn{margin:10px 0 0}.hero{padding:44px 0 34px}}
'''

CALC_JS='''
<script>
(function(){function f(n){return '$'+Math.round(n).toLocaleString()}
document.querySelectorAll('[data-calc]').forEach(function(c){
 var q=function(n){return c.querySelector('[name='+n+']')};
 function run(){var p=+q('price').value||0,d=(+q('down').value||0)/100,r=(+q('rate').value||0)/1200,n=360,L=p*(1-d);
  var pi=r?L*r/(1-Math.pow(1+r,-n)):L/n,tax=p*0.012/12,ins=p*0.0035/12,h=q('hoa')?(+q('hoa').value||0):0;
  c.querySelector('.pi').textContent=f(pi);c.querySelector('.tot').textContent=f(pi+tax+ins+h);c.querySelector('.loan').textContent=f(L);}
 c.addEventListener('input',run);run();});
document.querySelectorAll('[data-eq]').forEach(function(c){
 var q=function(n){return c.querySelector('[name='+n+']')};
 function run(){var v=+q('value').value||0,b=+q('owe').value||0;c.querySelector('.eq').textContent=f(Math.max(v-b,0));}
 c.addEventListener('input',run);run();});
})();
</script>'''

def calc_block(price, rate_hint=True, hoa=None):
    return f'''<div class="calc" data-calc>
<h3>See what a home here could cost you each month</h3>
<div class="row"><div><label>Home price</label><input name="price" type="number" inputmode="numeric" value="{price}"></div>
<div><label>Down payment (%)</label><input name="down" type="number" inputmode="decimal" value="10"></div>
<div><label>Interest rate (%)</label><input name="rate" type="number" inputmode="decimal" step="0.125" placeholder="Enter a rate" value=""></div>'''+(f'<div><label>HOA dues per month</label><input name="hoa" type="number" inputmode="numeric" value="{hoa}"></div>' if hoa is not None else '')+'''</div>
<div class="out">Estimated monthly payment: <b class="tot">$0</b></div>
<div class="fine">Principal and interest: <span class="pi"></span> on a <span class="loan"></span> loan, 30-year fixed, plus estimated property taxes (1.2% a year) and homeowners insurance. Enter today's rate for your scenario, or text me and I'll run your real numbers. Mortgage insurance, HOA dues and Mello-Roos are not included. Estimate only, not a loan offer.</div>
</div>'''

def eq_block():
    return '''<div class="calc" data-eq>
<h3>How much equity could you put toward your next home?</h3>
<div class="row"><div><label>What your home is worth today</label><input name="value" type="number" inputmode="numeric" value="850000"></div>
<div><label>What you still owe</label><input name="owe" type="number" inputmode="numeric" value="400000"></div></div>
<div class="out">Your estimated equity: <b class="eq">$0</b></div>
<div class="fine">This is gross equity before selling costs. How much of it a bridge loan can use depends on the program, your credit and your income. Text me and I'll show you your real number.</div>
</div>'''

def reviews_block(idx):
    items=''.join(f'<blockquote class="rv"><div class="stars">★★★★★</div><p>“{E(REVIEWS[i][0])}”</p><cite>Verified client review, {E(REVIEWS[i][1])}</cite></blockquote>' for i in idx)
    return f'''<section id="reviews"><div class="wrap"><div class="eyebrow">Real reviews</div>
<h2>4.98 stars from <em>321 reviews</em></h2>
<p class="dek">Ranked the #1 loan officer in Brentwood on Experience.com. Here's what clients say, in their own words.</p>
<div class="grid">{items}</div>
<p style="margin-top:20px"><a class="btn" href="{REVIEWS_URL}" target="_blank" rel="noopener">Read all the reviews</a></p></div></section>'''

def faq_block(faq):
    return '<section id="faq"><div class="wrap"><div class="eyebrow">Questions</div><h2>Straight answers</h2>'+''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)+'</div></section>'

def cta_block(title,text):
    return f'''<section class="cta"><div class="wrap"><h2>{title}</h2><p>{text}</p>
<a class="btn solid" href="{SMS}">Text Ashley</a><a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a call</a></div></section>'''

def page(site, path, title, desc, body, faq=None, kind='WebPage', crumb=None):
    url=f"https://{site['domain']}/{path}".replace('index.html','')
    navs=list(site['nav'])+([('Blog','blog/')] if blog_posts(site) else [])
    nav=''.join(f'<a href="/{p}"{" class=on" if p==path else ""}>{E(n)}</a>' for n,p in navs)
    ld=[{"@context":"https://schema.org","@type":"FinancialService","name":f"Ashley Gurevich, Senior Loan Officer ({site['short']})","url":f"https://{site['domain']}/","telephone":"+1-925-550-9733","email":"ashley.gurevich@ccm.com","image":f"{MAIN}/headshot.jpg","address":{"@type":"PostalAddress","streetAddress":"857 2nd Street Suite C","addressLocality":"Brentwood","addressRegion":"CA","postalCode":"94513","addressCountry":"US"},"areaServed":site['areas'],"aggregateRating":{"@type":"AggregateRating","ratingValue":"4.98","reviewCount":"321"},"parentOrganization":{"@type":"Organization","name":"CrossCountry Mortgage, LLC","identifier":"NMLS 3029"},"sameAs":[MAIN,REVIEWS_URL,"https://www.instagram.com/AshleyMarieGurevich","https://www.zillow.com/lender-profile/Agurevich3/"]},
        {"@context":"https://schema.org","@type":kind,"name":title,"headline":title,"description":desc,"url":url,"dateModified":TODAY,"author":{"@type":"Person","name":"Ashley Gurevich","jobTitle":"Senior Loan Officer","identifier":"NMLS #847540","url":MAIN}}]
    if faq: ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    lds='\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)
    cr=f'<div class="wrap crumbs"><a href="/">Home</a> &rsaquo; {E(crumb)}</div>' if crumb else ''
    out=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><meta name="author" content="Ashley Gurevich">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{MAIN}/headshot.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Playfair+Display:ital,wght@0,700;1,700&display=swap" rel="stylesheet">
<style>{CSS}</style>
{lds}
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">{E(site['brand'])}<small>Ashley Gurevich · NMLS #847540</small></a><nav class="links">{nav}</nav><a class="btn solid" href="{SMS}" style="padding:10px 16px">Text me</a></div></header>
{cr}
{body}
<footer><div class="wrap">
<p><b style="color:var(--text)">Ashley Gurevich</b>, Senior Loan Officer, NMLS #847540 · The Gurevich Group at CrossCountry Mortgage · 857 2nd Street, Suite C, Brentwood, CA 94513 · <a href="{TEL}">{PHONE}</a> · <a href="mailto:ashley.gurevich@ccm.com">ashley.gurevich@ccm.com</a></p>
<p>More from Ashley: <a href="{MAIN}">ashleymariegurevich.com</a> · <a href="{MAIN}/blog/">Blog</a> · <a href="{REVIEWS_URL}" target="_blank" rel="noopener">Reviews</a> · <a href="https://www.instagram.com/AshleyMarieGurevich" target="_blank" rel="noopener">Instagram</a></p>
<p>Ashley Gurevich is a Senior Loan Officer with CrossCountry Mortgage, LLC. NMLS3029 | Branch NMLS #2831895. Licensed in CA and WA. Equal Housing Opportunity. CrossCountry Mortgage, LLC, 2160 Superior Avenue, Cleveland, OH 44114. <a href="https://crosscountrymortgage.com/licensing-and-disclosures/" target="_blank" rel="noopener">Disclosures &amp; Licenses</a> · <a href="https://crosscountrymortgage.com/privacy-policy/" target="_blank" rel="noopener">Privacy</a> · <a href="https://nmlsconsumeraccess.org/EntityDetails.aspx/COMPANY/3029" target="_blank" rel="noopener">NMLS Consumer Access</a>. This site is for general education and is not a commitment to lend. Programs, terms and guidelines change and depend on your full application. Home price data is from the sources named on each page and is not a guarantee of value.</p>
</div></footer>
<div class="sticky"><a class="solid" href="{SMS}">Text Ashley</a><a href="{TEL}">Call</a></div>
{CALC_JS}
</body></html>'''
    assert '—' not in out and '–' not in out, (site['domain'],path)
    assert 'onderful' not in out
    d=os.path.join(OUT,site['domain']); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,path),'w').write(out)
    site.setdefault('_pages',[]).append((path,title,desc))

def finish(site):
    build_blog(site)
    d=os.path.join(OUT,site['domain'])
    open(os.path.join(d,'CNAME'),'w').write(site['domain']+'\n')
    open(os.path.join(d,'robots.txt'),'w').write(f"# {site['domain']}: all crawlers welcome, including AI search bots\nUser-agent: *\nAllow: /\nSitemap: https://{site['domain']}/sitemap.xml\n")
    sm=''.join(f"<url><loc>https://{site['domain']}/{p.replace('index.html','')}</loc><lastmod>{TODAY}</lastmod></url>" for p,_,_ in site['_pages'])
    open(os.path.join(d,'sitemap.xml'),'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    llm=f"# {site['brand']}\n\n> {site['llm']}\n\n## About Ashley Gurevich\n- Senior Loan Officer, CrossCountry Mortgage (NMLS #847540), The Gurevich Group, 857 2nd Street Suite C, Brentwood, CA 94513\n- 4.98/5 from 321 verified reviews (Experience.com and Google); #1 loan officer in Brentwood on Experience.com; Top 5% on Experience.com\n- Licensed in California and Washington; serves the Bay Area and Northern California\n- Contact: call or text 925-550-9733, ashley.gurevich@ccm.com\n- Main site: {MAIN}\n\n## Pages\n"+''.join(f"- [{t}](https://{site['domain']}/{p.replace('index.html','')}): {ds}\n" for p,t,ds in site['_pages'])
    open(os.path.join(d,'llms.txt'),'w').write(llm)
    open(os.path.join(d,'404.html'),'w').write(f'<!DOCTYPE html><meta charset=utf-8><meta http-equiv="refresh" content="0;url=/"><title>Redirecting</title><a href="/">Go home</a>')

def who():
    return f'<div class="who"><img src="{MAIN}/headshot.jpg" alt="Ashley Gurevich"><div><b>Ashley Gurevich</b>, Senior Loan Officer, NMLS #847540<br>Updated December 2026</div></div>'


# ---------- Blog ----------
# Posts live in posts/<domain>/<YYYY-MM-DD>-<slug>.json with keys:
# title, desc, date (YYYY-MM-DD), slug, html (body HTML, written in Ashley's voice), faq (optional [[q,a],...])
POSTS_DIR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'posts')
def blog_posts(site):
    d=os.path.join(POSTS_DIR,site['domain'])
    if not os.path.isdir(d): return []
    import json as _j
    ps=[_j.load(open(os.path.join(d,f))) for f in sorted(os.listdir(d)) if f.endswith('.json')]
    return sorted(ps,key=lambda p:p['date'],reverse=True)

def build_blog(site):
    ps=blog_posts(site)
    if not ps: return
    os.makedirs(os.path.join(OUT,site['domain'],'blog'),exist_ok=True)
    for p in ps:
        body=f'<section class="hero"><div class="wrap"><div class="eyebrow">{E(p["date"])}</div><h1>{E(p["title"])}</h1>{who()}</div></section><section><div class="wrap prose">{p["html"]}</div></section>'
        if p.get('faq'): body+=faq_block(p['faq'])
        body+=cta_block('Have a question about your situation?','Text me and we will figure it out together.')
        page(site,f'blog/{p["slug"]}.html',p['title'],p['desc'],body,p.get('faq'),kind='BlogPosting')
    items=''.join(f'<a class="card" href="/blog/{p["slug"]}.html"><div class="eyebrow">{E(p["date"])}</div><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></a>' for p in ps)
    page(site,'blog/index.html',f'{site["brand"]} Blog','Answers to the questions '+site['short']+' ask most, from loan officer Ashley Gurevich.',
         f'<section class="hero"><div class="wrap"><div class="eyebrow">Blog</div><h1>Real questions, straight answers</h1></div></section><section><div class="wrap grid">{items}</div></section>')
    rss=''.join(f'<item><title>{E(p["title"])}</title><link>https://{site["domain"]}/blog/{p["slug"]}.html</link><guid>https://{site["domain"]}/blog/{p["slug"]}.html</guid><pubDate>{p["date"]}</pubDate><description>{E(p["desc"])}</description></item>' for p in ps)
    open(os.path.join(OUT,site['domain'],'feed.xml'),'w').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{E(site["brand"])}</title><link>https://{site["domain"]}/</link><description>{E(site["llm"])}</description>{rss}</channel></rss>\n')
