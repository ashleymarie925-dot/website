from build import *
from content_niche import article_page, home_page
ZS='<a href="https://www.zillow.com/local-info/CA-San-Francisco/" target="_blank" rel="noopener">Zillow</a>'
s=dict(domain='buybeforeyousellsf.com',brand='Buy Before You Sell SF',short='Buy Before You Sell San Francisco',areas=['San Francisco, CA','San Francisco Bay Area'],
 nav=[('Home','index.html'),('Why buy first in SF','why-buy-first-in-sf.html'),('Bridge loan vs HELOC','bridge-loan-vs-heloc.html'),('55+ and Prop 19','prop-19-buy-before-you-sell.html')],
 llm='Buy Before You Sell in San Francisco: how SF homeowners use a bridge loan on their current home to buy the next one first, write a non-contingent offer in a fast, over-asking market, and sell on their own timeline. From loan officer Ashley Gurevich, CrossCountry Mortgage.')
faq=[("Can I buy a home in San Francisco before I sell my current one?","Yes. A bridge loan uses the equity in your current home toward the down payment on your next one, so your offer doesn't depend on selling first."),
 ("Why does buying first matter so much in San Francisco?",f"SF homes move fast and often sell over asking. Zillow showed San Francisco homes going pending in around 14 days, with about 76% selling over list price (July 2026). An offer that depends on selling your current home first has a hard time competing."),
 ("How long do I have to sell my current home?","With the bridge loan I use, there are no payments for the first 4 months, and you have 4 months plus up to 2 extensions to sell and pay it off."),
 ("Is a bridge loan better than a HELOC?","A HELOC can work if you open it before you list, because most banks won't open one on a home that's already for sale. If you're already moving, a bridge loan is built for this."),
 ("I'm 55 or older. Can I keep my property tax base?","California's Prop 19 lets eligible homeowners 55 and older transfer their tax base to a replacement home within two years of selling. Confirm your eligibility with your CPA or the county assessor.")]
home_page(s,'Buy Before You Sell in San Francisco: Bridge Loans for SF Move-Up Buyers','Buy your next San Francisco home before you sell. How bridge loans help SF homeowners write non-contingent offers in a fast, over-asking market. From Ashley Gurevich (4.98 stars, 321 reviews).',
 'San Francisco · Buy Before You Sell','Buy your next SF home <em>before</em> you sell','In a city where homes go pending in about two weeks and most sell over asking, an offer that waits on your sale rarely wins. Here\'s how to buy first.',
 "Yes, you can buy your next San Francisco home before you sell the one you're in. My Buy Before You Sell program uses a bridge loan on your current home's equity for the next down payment, with no payments for the first 4 months, so your offer can compete like a non-contingent one.",
 ["You own a condo or home in the city and need more space for your family","You lost out on a home because your offer depended on selling first","You want to move once, not into a rental in between","You're moving from SF to the Peninsula, Marin or the East Bay and want to buy there first","You're 55 or older and want to keep your low property tax base"],
 ["<b>We look at your equity.</b> SF homeowners often have more than they realize.","<b>The bridge loan unlocks it.</b> Your current home's equity goes toward the next down payment, with no payments for the first 4 months.","<b>You write a strong offer.</b> In a fast market, not being tied to a sale matters.","<b>You move once.</b> No short-term rental, no double move.","<b>You sell the right way.</b> Staged, priced right, on your timeline: 4 months plus up to 2 extensions."],
 [("Why buy first in SF","How the pace of the SF market changes the math.","/why-buy-first-in-sf.html"),("Bridge loan vs HELOC","The timing trap most people miss.","/bridge-loan-vs-heloc.html"),("55+ and Prop 19","Buy first, sell second, keep your tax base.","/prop-19-buy-before-you-sell.html")],
 faq,[2,1,4],("Own in San Francisco and ready for what's next?","Text me what you own and what you want to buy next. We'll map out your equity and your options together."),
 extra=f'''<section><div class="wrap"><div class="eyebrow">The SF market right now</div><h2>Why waiting on your sale is risky here</h2>
<div class="stats"><div class="stat"><div class="n">$1,416,278</div><div class="l">Typical SF home value, up 11.6% in a year</div></div><div class="stat"><div class="n">~14 days</div><div class="l">Time to pending</div></div><div class="stat"><div class="n">76%</div><div class="l">Of sales over list price</div></div></div>
<p class="src">Source: {ZS}, data through July 2026, checked December 1, 2026.</p></div></section>
<section><div class="wrap"><div class="eyebrow">Your numbers</div><h2>Start with your equity</h2>{eq_block()}</div></section>
<section><div class="wrap"><div class="eyebrow">Also serving the whole Bay Area</div><h2>More guides</h2><div class="grid"><div class="card"><h3>Buy Before You Sell Bay Area</h3><p>The full guide for homeowners across the Bay Area.</p><a class="more" href="https://buybeforeyousellbayarea.com/">Open</a></div><div class="card"><h3>Tech buyers</h3><p>RSUs, bonuses and IPO timing.</p><a class="more" href="https://techbuyerhomeloans.com/">Open</a></div><div class="card"><h3>Self-employed</h3><p>Qualify on your real income.</p><a class="more" href="https://selfemployedhomeloansbayarea.com/">Open</a></div></div></div></section>''')
article_page(s,'why-buy-first-in-sf.html','Why San Francisco Homeowners Should Buy Before They Sell','In San Francisco, homes go pending in about two weeks and most sell over asking. Why contingent offers struggle, and how a bridge loan lets SF homeowners buy first.',
 'Why buy first in SF','Why buying first <em>matters</em> in San Francisco','A fast, over-asking market changes the math on contingent offers.',
 "In San Francisco, homes have been going pending in around 14 days with about 76% selling over list price (Zillow, July 2026). An offer that depends on selling your current home first has a hard time competing, so buying first with a bridge loan can be the difference.",
 [("What does the SF market look like right now?",[f"According to {ZS}, the typical San Francisco home was worth $1,416,278 in July 2026, up 11.6% from a year earlier. Homes were going pending in about 14 days, and about 76% sold over list price."]),
  ("Why do contingent offers struggle here?",["When most homes sell over asking in about two weeks, sellers have choices. An offer that says \"only if my house sells\" usually comes with a kick-out clause, and in a market this fast, someone else is often ready to go. I've seen people lose the home they love this way."]),
  ("So what's the better way?",["Honestly, when I first started as a loan officer, I would have told you to sell first too. But when you know better, you do better. With a bridge loan, the equity in your current home goes toward the next down payment, with no payments for the first 4 months. You make a strong offer, move once, then sell your old home staged and priced right."]),
  ("What about moving out of the city?",["A lot of SF homeowners are moving to the Peninsula, Marin or the East Bay for more space. Buy Before You Sell works the same way: buy there first, then sell here on your timeline. Let's talk. There's very likely a better path than the one you've been told about."])],
 faq[:3],[2,4,1],("Let's map out your move","Text me what you own and what you want to buy next."))
# reuse BBYS bay area article content for two pages by copying generated files with SF branding
import shutil,re
src='/home/claude/microsites/sites/buybeforeyousellbayarea.com'
for f in ['bridge-loan-vs-heloc.html','prop-19-buy-before-you-sell.html']:
    t=open(f'{src}/{f}').read()
    t=t.replace('https://buybeforeyousellbayarea.com/','https://buybeforeyousellsf.com/').replace('>Buy Before You Sell Bay Area<','>Buy Before You Sell SF<').replace('(Buy Before You Sell)','(Buy Before You Sell San Francisco)')
    t=re.sub(r'<nav class="links">.*?</nav>','<nav class="links">'+''.join(f'<a href="/{p}"{" class=on" if p==f else ""}>{n}</a>' for n,p in s['nav'])+'</nav>',t,count=1,flags=re.S)
    t=t.replace('"areaServed": ["San Francisco Bay Area", "Contra Costa County, CA", "Northern California"]','"areaServed": ["San Francisco, CA", "San Francisco Bay Area"]')
    open(f'{OUT}/{s["domain"]}/{f}','w').write(t)
    title=re.search(r'<title>(.*?)</title>',t).group(1); desc=re.search(r'name="description" content="(.*?)"',t).group(1)
    s['_pages'].append((f,html.unescape(title),html.unescape(desc)))
finish(s)
print('sf done')
