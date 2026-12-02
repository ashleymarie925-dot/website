from build import *

def article_page(site,path,title,desc,eyebrow,h1,dek,answer,sections,faq,rv,cta,extra=''):
    secs=''.join(f'<h2>{E(h)}</h2>'+''.join(f'<p>{p}</p>' if not p.startswith('<') else p for p in ps) for h,ps in sections)
    body=f'''<div class="hero"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><p class="dek">{dek}</p>
<div class="answer"><div class="lbl">The short answer</div><p>{E(answer)}</p></div>{who()}</div></div>
<section><div class="wrap"><article class="post">{secs}</article>{extra}</div></section>
{reviews_block(rv)}{faq_block(faq)}{cta_block(*cta)}'''
    page(site,path,title,desc,body,faq,kind='Article',crumb=eyebrow)

def home_page(site,title,desc,eyebrow,h1,dek,answer,you,steps,cards,faq,rv,cta,extra=''):
    you_h=''.join(f'<li>{E(y)}</li>' for y in you)
    st=''.join(f'<li>{s}</li>' for s in steps)
    cd=''.join(f'<div class="card"><h3>{E(t)}</h3><p>{E(d)}</p><a class="more" href="{h}">Read more</a></div>' for t,d,h in cards)
    body=f'''<div class="hero"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><p class="dek">{dek}</p>
<div class="answer"><div class="lbl">The short answer</div><p>{E(answer)}</p></div>
<p style="margin-top:26px"><a class="btn solid" href="{SMS}">Text me your situation</a><a class="btn" href="#how">See how it works</a></p>{who()}</div></div>
<section><div class="wrap"><div class="eyebrow">Sound like you?</div><h2>This is for you if...</h2><ul class="you">{you_h}</ul></div></section>
<section id="how"><div class="wrap"><div class="eyebrow">How it works</div><h2>One step at a time</h2><ol class="steps">{st}</ol></div></section>
{extra}
<section><div class="wrap"><div class="eyebrow">Guides</div><h2>Go deeper</h2><div class="grid">{cd}</div></div></section>
{reviews_block(rv)}{faq_block(faq)}{cta_block(*cta)}'''
    page(site,'index.html',title,desc,body,faq)

CITY_LINKS='<section><div class="wrap"><div class="eyebrow">Buying in East County and beyond</div><h2>City guides</h2><div class="grid">'+''.join(f'<div class="card"><h3>{c}</h3><p>Prices, schools and financing for {c} buyers.</p><a class="more" href="https://buyingahomein{c.lower().replace(" ","")}.com/">Open the guide</a></div>' for c in ['Brentwood','Antioch','Oakley','Concord','Walnut Creek'])+'</div></div></section>'

# ---------- Buy Before You Sell ----------
s=dict(domain='buybeforeyousellbayarea.com',brand='Buy Before You Sell Bay Area',short='Buy Before You Sell',areas=['San Francisco Bay Area','Contra Costa County, CA','Northern California'],
 nav=[('Home','index.html'),('How it works','how-it-works.html'),('Bridge loan vs HELOC','bridge-loan-vs-heloc.html'),('55+ and Prop 19','prop-19-buy-before-you-sell.html')],
 llm='Buy Before You Sell in the Bay Area: how homeowners use a bridge loan on their current home to buy the next one first, move once, and sell on their own timeline. From loan officer Ashley Gurevich, CrossCountry Mortgage, Brentwood CA.')
faq=[("Can I buy a new house before selling my current one in California?","Yes. A bridge loan uses the equity in your current home toward the down payment on your next one, so you don't have to wait for your home to sell first."),
 ("How long do I have to sell my current home?","With the bridge loan I use, there are no payments for the first 4 months, and you have 4 months plus up to 2 extensions to sell your previous home and pay off the bridge loan."),
 ("Is a bridge loan better than a HELOC?","A HELOC can work if you open it before you list, because most banks won't open one on a home that's already for sale. If you're already moving, a bridge loan is built for exactly this."),
 ("Do I have to qualify for both payments?","It depends on your income and the program. That's exactly what we look at up front in your game plan, so you know your options before you fall in love with a house."),
 ("Can business owners use Buy Before You Sell?","Yes. I've paired a bridge loan with a bank statement loan for self-employed clients so they could qualify on their real income and buy before they sold."),
 ("What areas do you serve?","I'm based in Brentwood and help homeowners across the Bay Area and Northern California, plus Washington State.")]
home_page(s,'Buy Before You Sell in the Bay Area: Bridge Loans for Move-Up Buyers','Buy your next Bay Area home before you sell the one you live in. How Buy Before You Sell and bridge loans work, with no payments for the first 4 months. From Ashley Gurevich (4.98 stars, 321 reviews).',
 'Bay Area · Buy Before You Sell','Buy your next home <em>before</em> you sell','Your down payment is tied up in the house you live in. Here\'s how Bay Area homeowners buy first, move once, and sell on their own timeline.',
 "Yes, you can buy your next home before you sell the one you're in. My Buy Before You Sell program uses a bridge loan on your current home's equity for the next down payment, with no payments for the first 4 months, so you can move once and sell on your own timeline.",
 ["You found the right next home, but your equity is stuck in the one you live in","You don't want to rush a sale, rent short-term, or move twice","You lost a home before because your offer depended on selling first","Your family has outgrown your home, or the kids moved out and it's time to downsize","You're 55 or older and want to keep your low property tax base"],
 ["<b>We look at your equity.</b> What your home is worth, what you owe, and what that frees up.","<b>The bridge loan unlocks it.</b> Your current home's equity goes toward the down payment on the next one, with no payments for the first 4 months.","<b>You write a strong offer.</b> Your purchase isn't tied to selling first, so it competes like any non-contingent offer.","<b>You move once.</b> Settle in without a race against the clock.","<b>You sell the right way.</b> Repairs, cleaning, staging and a real pricing plan with your agent. You have 4 months plus up to 2 extensions."],
 [("How it works, step by step","The full walkthrough, plus a real client story.","/how-it-works.html"),("Bridge loan vs HELOC","Which one fits, and the timing trap most people miss.","/bridge-loan-vs-heloc.html"),("55+ and Prop 19","Buy first, sell second, and keep your tax base.","/prop-19-buy-before-you-sell.html")],
 faq,[2,1,3],("Thinking about buying before you sell?","Text me what you own and what you want to buy next. We'll map out your equity, your timeline and your options together."),
 extra=f'<section><div class="wrap"><div class="eyebrow">Your numbers</div><h2>Start with your equity</h2>{eq_block()}</div></section>'+CITY_LINKS)
article_page(s,'how-it-works.html','How Buy Before You Sell Works (Bridge Loan Step by Step)','How Buy Before You Sell works in the Bay Area: using a bridge loan on your current home to buy first, move once, and sell on your timeline. Real client story from Ashley Gurevich.',
 'How it works','How Buy Before You Sell <em>actually</em> works','Step by step, plus a real story from clients who did it.',
 "A bridge loan puts the equity in your current home toward the down payment on your next one. You buy first, move once, and pay the bridge loan off when your old home sells.",
 [("What most people are told to do",["Most people are told to sell first. List the house, stage it while you're still living in it, hope for an offer in a few days, and try to line up both closings at the same time.","Honestly, when I first started as a loan officer, that would have been my advice too. But when you know better, you do better."]),
  ("What does it look like in real life?",["I had clients who owned a business and a townhouse they wanted to sell. Two days into the process, they found their dream home. Their down payment was tied up in the townhouse.","We used a bank statement loan to qualify them on the income their business actually earns, and a bridge loan to put their townhouse equity toward the down payment. They got the keys before their townhouse was even listed.",f'Read the full story on my blog: <a href="{MAIN}/blog/buy-before-you-sell-bridge-loan-client-story">How a bridge loan got my clients into their dream home before they sold</a>.']),
  ("Step by step",['<ol><li>We look at your equity.</li><li>The bridge loan unlocks it for your next down payment, with no payments for the first 4 months.</li><li>You make a strong offer that isn\'t tied to selling first.</li><li>You move once.</li><li>You repair, clean, stage and price your old home the right way, with 4 months plus up to 2 extensions to sell.</li><li>When it sells, the bridge loan is paid off.</li></ol>',"No fire sale. No panic. No taking whatever price the market gives you that week because the clock is running."]),
  ("Why buy first?",["Homes are taking longer to sell. In Contra Costa County, the median home sat on the market for 39 days in September 2026, up from 31 days in May (<a href=\"https://alfred.stlouisfed.org/series?seid=MEDDAYONMAR6013\" target=\"_blank\" rel=\"noopener\">Realtor.com data via FRED</a>). More days on market means more time in limbo if you sell first."]),
  ("The takeaway",["I've seen this go so many other ways. This is a much better way to do real estate. If you've been wondering how you could ever buy the next one without selling first, let's talk. There's very likely a better path than the one you've been told about."])],
 faq[:4],[2,4,1],("Let's map out your move","Text me what you own and what you want to buy next."))
article_page(s,'bridge-loan-vs-heloc.html','Bridge Loan vs HELOC: Which Is Better for Buying Before You Sell?','Bridge loan vs HELOC for move-up buyers in the Bay Area: the timing trap with HELOCs, how bridge loans work, and how to choose. From Ashley Gurevich.',
 'Bridge loan vs HELOC','Bridge loan or HELOC: <em>which one?</em>','Both can tap your equity. The timing is what decides it.',
 "A HELOC can work if you open it before you list, because most banks won't open one on a home that's already for sale. If you're already moving, a bridge loan is built for exactly this.",
 [("Here's the trap most people miss",["People plan to use a HELOC for their next down payment, list their home, and then find out the bank won't open a HELOC on a home that's on the market. By then it's too late."]),
  ("When does a HELOC make sense?",["If you're planning ahead and haven't listed yet, a HELOC can be a flexible tool. You open it while your home isn't for sale, then draw on it when you find the next one."]),
  ("When does a bridge loan make sense?",["If you're already moving, already listed, or you found the home and need to move now, a bridge loan is designed for this. With the one I use, there are no payments for the first 4 months, and you have 4 months plus up to 2 extensions to sell."]),
  ("So which one is right for you?",["It depends on your timeline, your equity and your income. We'll look at both with your real numbers and pick what fits. Who wants to guess on something this big? Not me!"])],
 faq[1:4],[3,2,5],("Not sure which one fits?","Text me and we'll compare both with your real numbers."))
article_page(s,'prop-19-buy-before-you-sell.html','Prop 19 and Buy Before You Sell for Homeowners 55+','Homeowners 55 and older: how California Prop 19 and Buy Before You Sell work together so you can buy your next home first and keep your property tax base.',
 '55+ and Prop 19','55 or older? Keep your <em>tax base</em> and buy first','How Prop 19 and Buy Before You Sell can work together.',
 "California's Prop 19 lets eligible homeowners 55 and older transfer their property tax base to a replacement home anywhere in the state, as long as the new home is bought within two years of selling the old one. Buying first and selling second can fit inside that window.",
 [("What is Prop 19?",["Prop 19 lets eligible homeowners who are 55 or older, severely disabled, or victims of a wildfire or natural disaster transfer their property tax base to a replacement home anywhere in California (<a href=\"https://www.boe.ca.gov/prop19/\" target=\"_blank\" rel=\"noopener\">California State Board of Equalization</a>). The replacement has to be bought or built within two years of selling the original."]),
  ("Why does it pair so well with buying first?",["A lot of empty nesters want to downsize, but they don't want to sell, pack up, rent and move twice. Buying first means you settle into the new home, then sell your old one on your timeline, and the two-year window gives you room to do it right."]),
  ("What should I do first?",["Check your Prop 19 eligibility with your CPA or the county assessor, then text me so we can map out your equity and your bridge loan options together. One step at a time."])],
 [faq[0],faq[1],("Does Prop 19 apply anywhere in California?","Yes. Under Prop 19, eligible homeowners can transfer their tax base to a replacement home anywhere in the state, within two years of selling. Confirm your eligibility with your CPA or county assessor.")],[5,3,0],("Ready to plan your next chapter?","Text me and we'll look at your equity and timeline together."))
finish(s)

# ---------- Self-employed ----------
s=dict(domain='selfemployedhomeloansbayarea.com',brand='Self-Employed Home Loans Bay Area',short='Self-employed buyers',areas=['San Francisco Bay Area','Northern California','California'],
 nav=[('Home','index.html'),('Bank statement loans','bank-statement-loans.html'),('Do I have to show more income?','pay-more-taxes-to-qualify.html')],
 llm='Home loans for self-employed borrowers and business owners in the Bay Area: bank statement loans that qualify you on your real deposits instead of the net income on your tax returns. From loan officer Ashley Gurevich, CrossCountry Mortgage, Brentwood CA.')
faq=[("Can I get a mortgage if I'm self-employed?","Yes. If your tax returns don't show your real income because of write-offs, a bank statement loan can qualify you using your business deposits instead."),
 ("What is a bank statement loan?","A bank statement loan uses your bank statements, often 12 months, to figure out your income instead of the net income on your tax returns. It's a non-QM loan made for business owners."),
 ("Is the rate higher on a bank statement loan?","Usually a little higher. But when you compare it to the extra taxes you'd pay to report more income and qualify the traditional way, it very often comes out ahead overall."),
 ("Do I have to wait two years and report more income?","Not necessarily. Many business owners are told to wait and report more income, which means paying more tax. A bank statement loan can let you keep following your CPA's strategy."),
 ("Is the bank statement loan handled in-house?","At my company, yes. We keep the file from start to finish, so we know from day one what income we can use.")]
home_page(s,'Self-Employed Home Loans in the Bay Area: Bank Statement Loans for Business Owners','Self-employed in the Bay Area? Qualify for a home on your real income with a bank statement loan, without reporting more income to the IRS first. From Ashley Gurevich (4.98 stars, 321 reviews).',
 'Bay Area · Self-employed buyers','Self-employed? Your tax returns <em>don\'t</em> have to tell your whole story','Business owners take the write-offs their CPA recommends. Here\'s how to buy a home on the income your business actually earns.',
 "Yes, you can buy a home when you're self-employed, even if your tax returns show a lot less than you really make. A bank statement loan uses your business deposits, often 12 months of statements, to qualify you on your real income.",
 ["You own a business and your CPA keeps your taxable income low","You've been told to wait a year or two and report more income","You're a 1099 contractor, realtor, consultant or creator","Your income is great but your tax returns don't show it","You want to buy now without overriding your CPA's tax strategy"],
 ["<b>Tell me about your business.</b> How you're paid and how long you've been at it.","<b>We gather your statements.</b> Often 12 months of bank statements.","<b>We add up your deposits.</b> Then apply the guideline math to find the income we can count.","<b>You get pre-approved.</b> On the income you actually earn.","<b>You shop and close.</b> Most of my purchases close in 14 to 21 days."],
 [("Bank statement loans explained","How they work and who they're for.","/bank-statement-loans.html"),("Do I have to pay more taxes to qualify?","The advice that costs business owners a fortune.","/pay-more-taxes-to-qualify.html"),("Buy before you sell","Pair it with a bridge loan if you own a home now.","https://buybeforeyousellbayarea.com/")],
 faq,[2,3,1],("Own a business? Let's see what you qualify for","Text me how you're paid, and we'll look at the best way to count your income."),extra=CITY_LINKS)
article_page(s,'bank-statement-loans.html','Bank Statement Loans in California: How Self-Employed Buyers Qualify','How bank statement loans work for self-employed buyers in California: 12 months of statements, deposits instead of tax returns, rates, and who they fit. From Ashley Gurevich.',
 'Bank statement loans','How a bank statement loan <em>works</em>','Qualifying on your deposits instead of your tax returns.',
 "A bank statement loan qualifies you using your bank statements, often 12 months of them, instead of the net income on your tax returns. It's made for business owners whose write-offs hide what they really earn.",
 [("Why don't tax returns work for a lot of business owners?",["Like many business owners, you follow your CPA's strategy and take the write-offs the tax code allows. That means the income on your tax returns is a lot lower than what your business actually brings in. Who wants to pay more taxes than they have to? Not me!"]),
  ("How is the income figured?",["We look at your bank statements, add up your deposits, and apply the guideline math to find the income we can count. For the clients in my <a href=\""+MAIN+"/blog/buy-before-you-sell-bridge-loan-client-story\">bridge loan story</a>, it was more than enough."]),
  ("What's the trade-off?",["Yes, a bank statement loan usually comes with a slightly higher rate. But when you put it side by side with the extra taxes you'd pay to qualify on the same income, it very often comes out as the clear winner."]),
  ("Why does in-house matter?",["At a lot of lenders, bank statement loans get sent out to a third-party broker, and then you cross your fingers. At my company, the bank statement loan is in-house, so we keep control of the file from start to finish and know from day one what income we can use."])],
 faq[:3],[2,3,5],("Let's look at your statements together","Text me and we'll see what your deposits can qualify you for."))
article_page(s,'pay-more-taxes-to-qualify.html','Do Self-Employed Buyers Have to Report More Income to Get a Mortgage?','Told to wait two years and report more income before you buy? Why business owners often have a better option, from Bay Area loan officer Ashley Gurevich.',
 'Report more income?','Do you have to pay <em>more taxes</em> to buy a home?','The advice that costs business owners tens of thousands of dollars.',
 "Not necessarily. Many business owners are told to wait a year or two and report more income on their tax returns before they buy. A bank statement loan can let you keep following your CPA's strategy and qualify on your real deposits instead.",
 [("Here's what a lot of people don't realize",["Many loan officers tell business owners to wait and report all of their income before they buy. In other words, they ask you to override your CPA's advice. And that means paying taxes, often a lot of taxes, when there's a better way."]),
  ("Why does that advice happen?",["In my experience, it's about control. At many lenders, bank statement loans are sent out to a third party. Loan officers don't want to risk a process they can't see, so they stick to tax return income."]),
  ("What's the better path?",["Keep your tax strategy, qualify on your deposits with a bank statement loan, and buy when the right home shows up. There's very likely a better path than the one you've been told about. Let's talk."])],
 faq[2:5],[2,1,3],("Told to wait? Let's get a second opinion","Text me and we'll look at your options before you change anything with your CPA."))
finish(s)

# ---------- Tech buyers ----------
s=dict(domain='techbuyerhomeloans.com',brand='Tech Buyer Home Loans',short='Tech home buyers',areas=['San Francisco Bay Area','Silicon Valley','Contra Costa County, CA'],
 nav=[('Home','index.html'),('RSU income','rsu-income-mortgage.html'),('IPO and your home','ipo-lockup-buying-a-home.html')],
 llm='Home loans for Bay Area tech employees: using RSU and bonus income to qualify, IPO lockup timing, and jumbo financing. From loan officer Ashley Gurevich, CrossCountry Mortgage, Brentwood CA.')
faq=[("Do RSUs count as income for a mortgage?","They can. Lenders generally want a history of vesting and a reason to believe it will continue. Most products require your company's stock to be publicly traded."),
 ("Can my bonus count as income?","A bonus with a track record can often count. A one-time sign-on bonus usually doesn't count as income, but that cash can help with your down payment."),
 ("Should I sell my stock for the down payment?","Not before you talk to your CPA and a lender. Selling can trigger taxes, and depending on your situation, your stock may help you qualify without being sold."),
 ("Can I buy during my company's IPO lockup?","You can buy, but shares in lockup usually can't be sold yet, which can change what counts toward your down payment or income. Plan the timing ahead."),
 ("Do jumbo loans require 20% down?","Not always. Some jumbo programs allow less than 20% down. It depends on the program and your full financial picture.")]
home_page(s,'Home Loans for Bay Area Tech Employees: RSUs, Bonuses and IPO Timing','Work in tech? How RSU and bonus income can count toward buying a Bay Area home, what to know about IPO lockups, and jumbo options. From Ashley Gurevich (4.98 stars, 321 reviews).',
 'Bay Area · Tech buyers','Your RSUs can help you <em>buy a home</em>','A lot of tech buyers leave buying power on the table. Here\'s how to count all of your compensation.',
 "Yes, RSU income can count toward qualifying for a mortgage. Lenders generally want a vesting history and a reason to believe it will continue, and most products require your company's stock to be publicly traded.",
 ["You work in tech and a big part of your pay is RSUs or bonus","Your base salary alone doesn't show your real buying power","Your company is about to IPO or just went public","You're thinking about selling stock for your down payment","You're shopping in jumbo territory: Walnut Creek, the Peninsula, the South Bay"],
 ["<b>Send me your comp details.</b> Base, bonus and your RSU vesting schedule.","<b>We look at what can count.</b> Vesting history, continuation and the stock itself.","<b>We plan your down payment.</b> Sell, hold, or use another path, with your CPA in the loop.","<b>You get pre-approved.</b> With all of your eligible income counted.","<b>You shop and close.</b> Most of my purchases close in 14 to 21 days."],
 [("RSU income and your mortgage","What counts, what doesn't, and why it matters.","/rsu-income-mortgage.html"),("IPO lockup and buying a home","Why timing matters when your company goes public.","/ipo-lockup-buying-a-home.html"),("Buying in Walnut Creek","A city guide for tech buyers on the 680 corridor.","https://buyingahomeinwalnutcreek.com/")],
 faq,[3,1,2],("Work in tech? Let's count all of your income","Text me your comp structure and we'll see what you can really buy."),
 extra=f'<section id="payment"><div class="wrap"><div class="eyebrow">Your numbers</div><h2>Run a payment</h2>{calc_block(1200000)}</div></section>'+CITY_LINKS)
article_page(s,'rsu-income-mortgage.html','Do RSUs Count as Income for a Mortgage? A Guide for Bay Area Tech Buyers','How RSU income can count toward qualifying for a mortgage: vesting history, continuation, publicly traded stock, and whether to sell for your down payment. From Ashley Gurevich.',
 'RSU income','Do RSUs count as <em>income</em>?','What tech buyers need to know before they shop.',
 "RSU income can count toward qualifying for a mortgage. Lenders generally look for a vesting history and a reason to believe it will continue, and most products require your company's stock to be publicly traded.",
 [("Why does this matter so much?",["Here's what a lot of people don't realize: if only your base salary is counted, your buying power can look much smaller than it really is. Counting eligible RSU income can change the price range you shop in."]),
  ("What do lenders look at?",["<ul><li>How long you've been receiving RSUs</li><li>Your vesting schedule going forward</li><li>Whether the stock is publicly traded (most products require it)</li><li>How the value is calculated for qualifying</li></ul>"]),
  ("Should I sell my RSUs for the down payment?",["Selling can trigger taxes and pulls money out of the market. Depending on your situation, your stock can help you qualify without being sold. Run it by your CPA, and run the loan options by me, before you hit sell."]),
  ("What about bonuses?",["A bonus with a track record can often count. A one-time sign-on bonus usually doesn't count as income, but that cash can go toward your down payment."])],
 faq[:3],[3,1,0],("Let's see what your RSUs add","Text me your vesting schedule and we'll look at it together."))
article_page(s,'ipo-lockup-buying-a-home.html','Your Company Just Went Public: Buying a Home During an IPO Lockup','Company going public? How an IPO lockup can affect your down payment and income for a mortgage, and how to plan your home purchase timing. From Ashley Gurevich.',
 'IPO and your home','Your company just went public. <em>Now what?</em>','Why timing your home purchase around a lockup matters.',
 "During an IPO lockup, shares usually can't be sold yet, which can change what counts toward your down payment or your income. Planning the timing ahead means you're ready the day the right home hits the market.",
 [("What is a lockup?",["After a company goes public, employees usually can't sell their shares for a set period. Until then, that stock may not be usable for your down payment."]),
  ("How does it affect buying a home?",["It can change what counts as assets for your down payment and how your equity compensation is treated as income. The details depend on your company, your grant and the loan program."]),
  ("What should I do now?",["Start the conversation before the lockup ends. We'll map out your options, your timeline and what you'll need, so when the right home shows up you're not scrambling. One step at a time."])],
 faq[2:5],[3,2,1],("IPO coming up? Let's plan your timing","Text me and we'll build your game plan before the lockup ends."))
finish(s)
print('niche done')
