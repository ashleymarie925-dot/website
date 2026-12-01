from build import *

CITIES=[
dict(city='Brentwood',domain='buyingahomeinbrentwood.com',
 value='$785,641',value_note='Zillow Home Value Index, August 2026, down 1.3% from a year earlier',
 pending='about 30 days',stat3=('Single-family median','$799,000','Redfin, recent sales'),
 src='<a href="https://www.zillow.com/brentwood-ca/home-values/" target="_blank" rel="noopener">Zillow</a> and <a href="https://www.redfin.com/living-in/CA/Brentwood/6/2112" target="_blank" rel="noopener">Redfin</a>, checked December 1, 2026',
 personal="Brentwood is home. My office is on 2nd Street, right across from Liberty High School, and this is where I'm raising my kids. When you buy here, you're working with someone who actually lives the commute, the summer U-pick weekends and the Friday night football games.",
 you=["You're renting in Brentwood or nearby and your rent feels like someone else's mortgage payment","You want more space and a backyard without leaving East County","You're moving up within Brentwood and need to buy before you sell","You're 55 or older and eyeing Summerset or Trilogy","You work in the Bay Area and want more home for your money"],
 life=[("Schools","Brentwood Union School District for elementary and middle school, then Liberty Union High School District: Liberty, Heritage and Freedom high schools."),("Getting around","Highway 4 is your main route west. The closest BART is Antioch station on eBART."),("Weekends","Downtown Brentwood, the farmers market, and U-pick cherries and corn every summer. Mount Diablo and Round Valley are close by."),("Neighborhoods","Everything from first homes to country club living. Deer Ridge, Brentwood Park and the 55+ communities of Summerset and Trilogy all sit in town.")],
 nhood="Redfin's recent numbers show a big range: Summerset II around $705,000 and Deer Ridge Country Club around $1,020,000. Condos ran around $455,000 and townhouses around $420,000, which is a real entry point for first-time buyers.",
 calc=785000,areas=["Brentwood, CA","Contra Costa County, CA"],near=['Antioch','Oakley','Discovery Bay']),
dict(city='Antioch',domain='buyingahomeinantioch.com',
 value='$591,983',value_note='Zillow Home Value Index, August 2026, down 1.4% from a year earlier',
 pending='about 17 days',stat3=('Sold over list','68%','Zillow, August 2026'),
 src='<a href="https://www.zillow.com/antioch-ca/home-values/" target="_blank" rel="noopener">Zillow</a> and <a href="https://www.redfin.com/living-in/CA/Antioch/6/588" target="_blank" rel="noopener">Redfin</a>, checked December 1, 2026',
 personal="Antioch is one of the best places in the whole Bay Area to buy your first home, and I help families do it every month. It's right next door to my Brentwood office, so I know the neighborhoods, the agents and what it actually takes to win an offer here.",
 you=["You're tired of renting and want a home of your own in the Bay Area","You want a real yard and a garage without a Walnut Creek price tag","You commute and want BART close by","You want to build equity now instead of waiting","You're buying with family or a co-buyer to make it work"],
 life=[("Schools","Antioch Unified School District serves most of the city, with Deer Valley, Antioch and Dozier-Libbey Medical high schools."),("Getting around","Highway 4 runs through town and the Antioch eBART station connects you to BART at Pittsburg/Bay Point."),("Weekends","Contra Loma Regional Park, Black Diamond Mines, the waterfront downtown on the San Joaquin River."),("Neighborhoods","Southeast Antioch neighborhoods like Dallas Ranch are popular with families, and older parts of town offer some of the lowest price points in the county.")],
 nhood="Redfin's recent numbers show single-family homes around $575,000, townhouses around $340,000 and condos around $270,000. Dallas Ranch ran around $571,000.",
 calc=590000,areas=["Antioch, CA","Contra Costa County, CA"],near=['Brentwood','Oakley','Concord']),
dict(city='Oakley',domain='buyingahomeinoakley.com',
 value='$656,649',value_note='Zillow Home Value Index, August 2026, down 1.1% from a year earlier',
 pending='about 30 days',stat3=('Sold over list','57%','Zillow, August 2026'),
 src='<a href="https://www.zillow.com/oakley-ca/home-values/" target="_blank" rel="noopener">Zillow</a> and <a href="https://www.redfin.com/city/13671/CA/Oakley/housing-market" target="_blank" rel="noopener">Redfin</a>, checked December 1, 2026',
 personal="Oakley sits right between Brentwood and Antioch, and it's one of my favorite places to help families buy. Newer homes, quiet streets, the Delta right there. It's just up the road from my office, so I know it well.",
 you=["You want a newer home with room to grow","You love the water and want the Delta close by","You're upgrading from a condo or townhouse","You want to stay in the Liberty high school district","You're moving up and need to buy before you sell"],
 life=[("Schools","Oakley Union Elementary School District, then Liberty Union High School District, with Freedom High School right in Oakley."),("Getting around","Highway 4 and Highway 160, with Antioch eBART a short drive west."),("Weekends","Big Break Regional Shoreline, the Delta waterways, boating and fishing, and community events downtown."),("Neighborhoods","Lots of newer construction across town, plus established neighborhoods with bigger lots.")],
 nhood="Oakley homes were selling in about 30 days with more than half going over list price, so a strong, clean offer matters.",
 calc=655000,areas=["Oakley, CA","Contra Costa County, CA"],near=['Brentwood','Antioch','Discovery Bay']),
dict(city='Concord',domain='buyingahomeinconcord.com',
 value='$722,165',value_note='Zillow Home Value Index, August 2026, down 0.5% from a year earlier',
 pending='about 23 days',stat3=('Condo median','$302,000','Redfin, recent sales'),
 src='<a href="https://www.zillow.com/concord-ca/home-values/" target="_blank" rel="noopener">Zillow</a> and <a href="https://www.redfin.com/living-in/CA/Concord/6/4150" target="_blank" rel="noopener">Redfin</a>, checked December 1, 2026',
 personal="Concord is where a lot of my buyers land when they want to be closer to work without giving up space. Two BART stations, real neighborhoods, and options at almost every price point. I help families buy here all the time.",
 you=["You commute to San Francisco or Oakland and want BART close","You're a first-time buyer looking at a condo or townhouse to get in","You want to be close to Walnut Creek without the Walnut Creek price","You love hiking and want Mount Diablo in your backyard","You're moving up from a condo to a single-family home"],
 life=[("Schools","Mount Diablo Unified School District serves most of Concord, including Clayton Valley Charter, Concord and Ygnacio Valley high schools."),("Getting around","Two BART stations, Concord and North Concord/Martinez, plus Highway 4, Highway 242 and I-680."),("Weekends","Todos Santos Plaza and its farmers market, Lime Ridge Open Space, and Mount Diablo State Park next door."),("Neighborhoods","From downtown condos to family neighborhoods in Clayton Valley and Dana Estates.")],
 nhood="Redfin's recent numbers show single-family homes around $792,500, townhouses around $540,000 and condos around $302,000. Clayton Valley Highlands ran around $765,000.",
 calc=720000,areas=["Concord, CA","Contra Costa County, CA"],near=['Walnut Creek','Antioch','Pleasant Hill']),
dict(city='Walnut Creek',domain='buyingahomeinwalnutcreek.com',
 value='$1,003,668',value_note='Zillow Home Value Index, January 2026',
 pending='about 31 days',stat3=('Single-family median','$1,400,000','Redfin, recent sales'),
 src='<a href="https://www.zillow.com/home-values/34637/walnut-creek-ca" target="_blank" rel="noopener">Zillow</a> and <a href="https://www.redfin.com/living-in/CA/Walnut-Creek/6/20635" target="_blank" rel="noopener">Redfin</a>, checked December 1, 2026',
 personal="I was born in Walnut Creek, so this one is personal. It's a city where a lot of buyers need a little more strategy: jumbo loans, RSU income, or buying before selling. That's exactly the kind of file I love.",
 you=["You work in tech or finance and want a walkable downtown and BART","You're moving up from Concord, Pleasant Hill or East County","You need a jumbo loan and want to put less than 20% down","Part of your income is RSUs or bonus and you want it counted","You're downsizing into Rossmoor or a downtown condo"],
 life=[("Schools","Depending on the address: Walnut Creek School District, Mount Diablo Unified, and the Acalanes Union High School District, which includes Las Lomas High."),("Getting around","Walnut Creek and Pleasant Hill/Contra Costa Centre BART stations, plus I-680 and Highway 24 to Oakland and San Francisco."),("Weekends","Downtown and Broadway Plaza, the Lesher Center for the Arts, and trails at Shell Ridge and Mount Diablo."),("Neighborhoods","Downtown condos, family neighborhoods like Northgate and Parkmead, and Rossmoor for 55+ living.")],
 nhood="Redfin's recent numbers show single-family homes around $1,400,000, townhouses around $925,000 and condos around $607,500. Many single-family purchases here are jumbo loans.",
 calc=1000000,areas=["Walnut Creek, CA","Contra Costa County, CA"],near=['Concord','Lafayette','Pleasant Hill']),
]

for c in CITIES:
    C=c['city']
    site=dict(domain=c['domain'],brand=f'Buying a Home in {C}',short=f'{C} home buyers',areas=c['areas'],
      nav=[('Home','index.html'),('First-time buyers','first-time-buyers.html'),('Moving up','move-up-buyers.html')],
      llm=f"A buyer's guide to buying a home in {C}, California, from local loan officer Ashley Gurevich: home prices, schools, commute, first-time buyer and move-up financing, with real client reviews.")
    faq=[(f"How much do I need to buy a home in {C}?",f"Many buyers in {C} start with 3% to 5% down on a conventional or FHA loan, and veterans may qualify with $0 down on a VA loan. The bigger number to know is your monthly payment, so we start there and build your game plan around it."),
         (f"What is the average home price in {C}?",f"Zillow's typical home value for {C} was {c['value']} ({c['value_note']}). Prices vary a lot by neighborhood and home type, so condos and townhouses can be a much lower entry point."),
         (f"How fast are homes selling in {C}?",f"Homes in {C} have been going pending in {c['pending']}, according to Zillow. Having a strong pre-approval before you shop makes a big difference."),
         (f"Can I buy in {C} before I sell my current home?","Yes. With my Buy Before You Sell program, a bridge loan uses the equity in your current home for the down payment on the next one, so you can move once and sell on your own timeline."),
         ("How fast can you close?","Most of my purchases close in as little as 14 to 21 days, so when the right home shows up, you're ready.")]
    s1,s2,s3=c['stat3']
    you=''.join(f'<li>{E(y)}</li>' for y in c['you'])
    life=''.join(f'<div class="card"><h3>{E(t)}</h3><p>{E(x)}</p></div>' for t,x in c['life'])
    body=f'''<div class="hero"><div class="wrap"><div class="eyebrow">{C}, California · Buyer's guide</div>
<h1>Buying a home in <em>{C}</em></h1>
<p class="dek">Prices, schools, commute, and exactly how to get from "just looking" to keys in hand. From a loan officer who works here every day.</p>
<div class="answer"><div class="lbl">The short answer</div><p>The typical home in {C} is worth about {c['value']} ({c['value_note']}). Many buyers get in with 3% to 5% down, and the first step is a pre-approval so you know your real price range before you fall in love with a house.</p></div>
<p style="margin-top:26px"><a class="btn solid" href="{SMS}">Text me to get pre-approved</a><a class="btn" href="#payment">Estimate your payment</a></p>
{who()}</div></div>
<section><div class="wrap"><div class="eyebrow">Sound like you?</div><h2>You'll feel right at home here if...</h2><ul class="you">{you}</ul>
<p>{E(c['personal'])}</p></div></section>
<section><div class="wrap"><div class="eyebrow">The {C} market right now</div><h2>What homes are going for</h2>
<div class="stats"><div class="stat"><div class="n">{c['value']}</div><div class="l">Typical home value</div></div><div class="stat"><div class="n">{c['pending'].replace('about ','~')}</div><div class="l">Time to pending</div></div><div class="stat"><div class="n">{s2}</div><div class="l">{E(s1)}</div></div></div>
<p style="margin-top:18px">{E(c['nhood'])}</p><p class="src">Sources: {c['src']}. Market numbers change every month; ask me for today's numbers on a specific home.</p></div></section>
<section><div class="wrap"><div class="eyebrow">Living in {C}</div><h2>Schools, commute and weekends</h2><div class="grid">{life}</div></div></section>
<section id="payment"><div class="wrap"><div class="eyebrow">Your numbers</div><h2>What would a {C} home cost each month?</h2>{calc_block(c['calc'])}</div></section>
<section><div class="wrap"><div class="eyebrow">How it works</div><h2>From looking to keys, one step at a time</h2>
<ol class="steps"><li><b>Get your game plan.</b> A soft pull application that won't hurt your credit, so we know exactly what you qualify for.</li><li><b>Get pre-approved.</b> A real pre-approval your agent can put in front of {C} sellers.</li><li><b>Shop with confidence.</b> You know your price range and your payment before you ever tour a home.</li><li><b>Make a strong offer.</b> Fast, clean financing helps you compete.</li><li><b>Close and move in.</b> Most of my purchases close in 14 to 21 days.</li></ol></div></section>
<section><div class="wrap"><div class="eyebrow">Keep reading</div><h2>Guides for {C} buyers</h2><div class="grid">
<div class="card"><h3>First-time buyers in {C}</h3><p>How much you really need, programs that help, and what to do first.</p><a class="more" href="/first-time-buyers.html">Read the guide</a></div>
<div class="card"><h3>Moving up in {C}</h3><p>How to buy your next home before you sell the one you're in.</p><a class="more" href="/move-up-buyers.html">Read the guide</a></div>
<div class="card"><h3>Buy Before You Sell</h3><p>My program for move-up buyers across the Bay Area.</p><a class="more" href="https://buybeforeyousellbayarea.com/">Learn more</a></div></div></div></section>
{reviews_block([0,4,6])}
{faq_block(faq)}
{cta_block(f"Ready to see what you can buy in {C}?","Text me and we'll start with a soft pull application. It won't run your credit, and you'll walk away with a clear game plan.")}'''
    page(site,'index.html',f'Buying a Home in {C}, CA: Prices, Schools and Financing (2026)',f'Thinking about buying a home in {C}, CA? Current home prices, schools, commute, and how to get pre-approved with local loan officer Ashley Gurevich (4.98 stars, 321 reviews).',body,faq)

    ft_faq=[(f"Do I need 20% down to buy in {C}?","No. Many first-time buyers put down 3% to 5%, and VA loans can be $0 down. Putting less down means mortgage insurance, but it also means you start building equity sooner."),
            ("Will getting pre-approved hurt my credit?","We start with a soft pull application, which doesn't affect your score. It gives us a clear picture of what you qualify for."),
            ("Can my family help with the down payment?","Yes. Gift funds from family are a common way to help, and they just need to be documented with a gift letter and a paper trail."),
            ("Are there first-time buyer programs in California?","Yes, including CalHFA programs and local down payment assistance. Which one fits depends on your income, the home and your goals, so we compare them together.")]
    body2=f'''<div class="hero"><div class="wrap"><div class="eyebrow">{C} · First-time buyers</div><h1>Buying your first home in <em>{C}</em></h1>
<p class="dek">Renting feels safe until you do the math. Here's how first-time buyers in {C} actually get in, step by step.</p>
<div class="answer"><div class="lbl">The short answer</div><p>Most first-time buyers in {C} don't need 20% down. Many start with 3% to 5%, and the best first step is a soft pull pre-approval so you know your real price range and monthly payment.</p></div>{who()}</div></div>
<section><div class="wrap"><article class="post">
<h2>What do most first-time buyers in {C} get wrong?</h2>
<p>Here's what a lot of people don't realize: they wait until they find a house to talk to a lender. By then, the right home is already gone. Getting your game plan first means you shop knowing your number, and your offer is ready the day you find the one.</p>
<h2>How much do I really need?</h2>
<p>The typical home in {C} is worth about {c['value']} ({c['value_note']}). On a home like that, 3% down is a very different number than 20%. We'll look at down payment, closing costs and reserves together so there are no surprises.</p>
<p>{E(c['nhood'])}</p>
<h2>What can help with the down payment?</h2>
<ul><li>Gift funds from family</li><li>CalHFA and local down payment assistance programs</li><li>Seller credits you negotiate in your offer</li><li>VA loans with $0 down for veterans and active military (my team waives our lender fees on VA loans)</li></ul>
<h2>What should I do first?</h2>
<ol><li>Text me and we'll do a soft pull application. It won't affect your score.</li><li>We build your game plan: price range, payment and cash to close.</li><li>You get a pre-approval letter your agent can use.</li><li>You go shopping with confidence.</li></ol>
<p>Want to play with the numbers first? Try the payment estimator below.</p></article>
<div id="payment" style="margin-top:30px">{calc_block(c['calc'])}</div></div></section>
{reviews_block([6,0,5])}
{faq_block(ft_faq)}
{cta_block("Let's build your game plan","Text me and we'll figure out your real price range in {C} together. One step at a time.".replace('{C}',C))}'''
    page(site,'first-time-buyers.html',f'First-Time Home Buyer Guide for {C}, CA (2026)',f'How first-time buyers get into a home in {C}, CA: how much you really need, down payment help, and the first step to take, from local loan officer Ashley Gurevich.',body2,ft_faq,kind='Article',crumb='First-time buyers')

    mu_faq=[(f"Can I buy my next home in {C} before I sell?","Yes. A bridge loan uses the equity in your current home for the next down payment, so your offer doesn't depend on selling first."),
            ("How long do I have to sell my current home?","With the bridge loan I use, there are no payments for the first 4 months, and you have 4 months plus up to 2 extensions to sell and pay it off."),
            ("Is a HELOC a better option?","A HELOC can work if you open it before you list, because most banks won't open one on a home that's already for sale. If you're already moving, a bridge loan is built for this."),
            ("I'm 55 or older. Can I keep my low property tax?","California's Prop 19 lets eligible homeowners 55 and older transfer their tax base to a replacement home within two years of selling. Check with your CPA or the county assessor for your situation.")]
    body3=f'''<div class="hero"><div class="wrap"><div class="eyebrow">{C} · Move-up buyers</div><h1>Moving up in <em>{C}</em> without moving twice</h1>
<p class="dek">You found the next home. Your down payment is tied up in the one you live in. Here's how to buy first and sell on your timeline.</p>
<div class="answer"><div class="lbl">The short answer</div><p>Yes, you can buy your next home in {C} before you sell. My Buy Before You Sell program uses a bridge loan on your current home's equity for the next down payment, with no payments for the first 4 months.</p></div>{who()}</div></div>
<section><div class="wrap"><article class="post">
<h2>Why not just sell first?</h2>
<p>Honestly, when I first started as a loan officer, that would have been my advice too. But when you know better, you do better. Selling first can mean rushing to list while you still live there, a short-term rental, and moving twice. Who wants to move twice? Not me!</p>
<h2>How does it work?</h2>
<ol><li>We look at your equity: what your home is worth and what you owe.</li><li>A bridge loan puts that equity toward your next down payment.</li><li>You write a strong offer that isn't tied to selling first.</li><li>You move once, then repair, clean and stage your old home the right way.</li><li>When it sells, the bridge loan is paid off.</li></ol>
<p>No fire sale. No panic. No taking whatever price the market gives you that week.</p>
<p>Read the full guide at <a href="https://buybeforeyousellbayarea.com/">buybeforeyousellbayarea.com</a>.</p></article>
<div style="margin-top:30px">{eq_block()}</div></div></section>
{reviews_block([2,1,3])}
{faq_block(mu_faq)}
{cta_block(f"Ready to move up in {C}?","Text me what you own and what you want to buy next. We'll map out your equity and your timeline together.")}'''
    page(site,'move-up-buyers.html',f'Move-Up Buyers in {C}, CA: Buy Before You Sell (2026)',f'How {C} homeowners buy their next home before selling: bridge loans, Buy Before You Sell, HELOC vs bridge, and Prop 19 for 55+, from Ashley Gurevich.',body3,mu_faq,kind='Article',crumb='Moving up')
    finish(site)
print('cities done')
