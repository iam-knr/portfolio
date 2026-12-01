import html

# Deep sections for the five pilot pages. Facts carry a source link. Proof is limited to my real work.
E = html.escape

def sky(kind):
    # Original abstract skylines. No real buildings are copied.
    import random
    rnd = random.Random(kind)
    gen = []
    x = 10
    while x < 290:
        w = rnd.choice([18,20,22,24,26]); h = rnd.choice([34,40,48,56,64,72,84]); gen.append((x, h, w)); x += w + rnd.choice([2,4,6])
    shapes = {
     'mumbai': [(10,60,22),(36,40,18),(58,72,24),(86,30,20),(110,56,26),(140,44,18),(162,80,22),(188,36,26),(218,62,20),(244,50,24),(272,70,20),(296,38,24)],
     'bengaluru': [(10,34,26),(40,52,20),(64,28,30),(98,64,22),(124,40,26),(154,58,18),(176,30,28),(208,48,22),(234,68,24),(262,36,20),(286,54,26)],
     'uae': [(10,40,20),(34,56,18),(56,30,22),(82,140,10),(96,70,22),(122,48,20),(146,90,16),(166,52,22),(192,44,18),(214,66,24),(242,38,20),(266,58,22),(292,34,18)],
     'saudi-arabia': [(10,44,24),(38,60,20),(62,36,26),(92,120,12),(108,84,20),(132,50,24),(160,66,18),(182,40,26),(212,58,22),(238,46,20),(262,72,18),(284,38,26)],
     'uk': [(10,42,22),(36,58,18),(58,34,24),(86,70,20),(110,100,8),(122,62,22),(148,46,18),(170,78,22),(196,40,26),(226,56,20),(250,44,24),(278,62,20)],
    }.get(kind, gen)
    rects = ''.join(f'<rect x="{x}" y="{150-h}" width="{w}" height="{h}" />' for x, h, w in shapes)
    wins = ''.join(f'<rect class="wn" x="{x+4}" y="{150-h+8+j*14}" width="4" height="5" />' for x, h, w in shapes for j in range(max(0, min(5, (h-12)//14))) if (x+j) % 3 != 0)
    return f'<svg class="sky" viewBox="0 0 320 156" role="img" aria-label="Stylised skyline artwork"><g class="bd">{rects}</g><g class="wns">{wins}</g><rect x="0" y="150" width="320" height="2" class="gd"/></svg>'

def tiles(items):
    out = ''
    for big, lab, src, url in items:
        out += f'<div class="tile rv"><b>{E(big)}</b><span>{E(lab)}</span><a href="{url}" rel="noopener" target="_blank">{E(src)}</a></div>'
    return f'<div class="bento">{out}</div>'

def kwtable(rows):
    body = ''.join(f'<tr><td>{E(a)}</td><td class="n">{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a, b, c, d in rows)
    return f'<div class="tablewrap"><table class="kt"><thead><tr><th>Search phrase</th><th>Searches a month</th><th>Page that answers it</th><th>What I do</th></tr></thead><tbody>{body}</tbody></table></div>'

def plays(items):
    return '<div class="pbs">' + ''.join(f'<div class="pb rv"><i>{n+1}</i><h3>{E(a)}</h3><p>{E(b)}</p></div>' for n, (a, b) in enumerate(items)) + '</div>'

def timeline(items):
    return '<ol class="tl">' + ''.join(f'<li class="rv"><span>{E(a)}</span><b>{E(b)}</b><p>{E(c)}</p></li>' for a, b, c in items) + '</ol>'

def limits(items):
    return '<ul class="lim">' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'

SRC_IAB = 'https://www.iabuk.com/news-article/digital-adspend-2025-uks-digital-ad-market-reaches-ps405bn'
SRC_WAS = 'https://wearesocial.com/uk/blog/2025/02/digital-2025-the-united-kingdom/'
SRC_EZ = 'https://focus.hidubai.com/uae-e-commerce-market-size-reaches-aed42-2-billion-in-2025/'
SRC_DR = 'https://datareportal.com/reports/digital-2025-saudi-arabia'
SRC_CST = 'https://www.cst.gov.sa/en/knowledge-center/reports/saudi-internet-25'
SRC_INC = 'https://inc42.com/features/bengaluru-regains-the-crown-of-indias-top-startup-hub/'
SRC_FED = 'https://thefederal.com/category/news/maharashtra-tops-india-startup-list-karnataka-comes-second-start-up-india-10-years-dpiit-226618'
SRC_TRX = 'https://analyticsindiamag.com/ai-startups/karnatakas-2025-funding-trends-hint-at-a-tougher-break-for-startups-ahead'
SRC_KP = 'Google Keyword Planner, 1 Dec 2026'
KPURL = 'https://ads.google.com/home/tools/keyword-planner/'

DEEP = {}

DEEP['mumbai'] = dict(
 label='Mumbai',
 facts=[('2 Bn+ USD','raised by Mumbai startups across 146 deals in 2025, mostly enterprise tech and financial services','Inc42 startup trends 2025',SRC_INC),
        ('35,992','recognised startups in Maharashtra at the end of 2025, the most of any state','The Federal, citing DPIIT',SRC_FED),
        ('70 to 170','monthly Google searches for Mumbai consultant phrases, so demand is narrow and specific','Google Keyword Planner, India',KPURL),
        ('₹511','cost per lead I reached on a Meta real estate campaign, down from ₹732, after OTP checks','My Meta case study','/blog/meta-lead-generation-case-study-otp-verified-leads/')],
 why=['Mumbai has the largest pool of agencies in India, so a business here is rarely short of choice. What it lacks is a clear reason to pick one. Most Mumbai firms I would work with sell something where trust and price are both under pressure: financial services, real estate, fashion, healthcare and professional services. In those categories the cheapest click is almost never the best one.',
      'The search data supports a narrow plan. Google shows around 170 monthly searches for "seo consultant mumbai" and about 70 for "digital marketing consultant mumbai". These are small numbers. I treat them as a sign that buyers in Mumbai often search for a service plus a problem, such as "lead generation for a clinic" or "Google Ads for a real estate project", not for a job title. So I build pages around the problem, and use the consultant phrase as one entry among several.'],
 kw=[('seo consultant mumbai','170','Services: SEO and AI search','Page with a Mumbai section, a clear audit offer and FAQ markup'),
     ('digital marketing consultant mumbai','70','This page','Answer first, proof, then a booking link'),
     ('digital marketing freelancer mumbai','30','This page (FAQ)','Direct answer on freelancer versus consultant'),
     ('performance marketing consultant mumbai','Under 10','Services: performance marketing','Targeted through the Meta and Google Ads case study'),
     ('digital marketing trainer mumbai','10','Training page','Team sessions, online or at your office')],
 plays=[('Real estate and property','Lead cost is not the goal, a site visit is. In my Meta case study, OTP checks raised lead cost per head but cut fake and dead leads, and that is the trade I would test first. I would set one target per project: cost per verified lead, then cost per site visit. A call centre or a CRM step must exist before more budget goes in.'),
        ('Financial and professional services','Claims need care here. I write pages that answer the question a buyer actually types, keep promises modest, and add schema so Google and AI answers can read who you are. Tracking covers calls, forms and WhatsApp clicks, because many enquiries here never touch a web form.'),
        ('Fashion and D2C brands','A crowded feed punishes weak creative faster than a weak budget. I would start with a small test budget across three creative angles, read the results after 7 to 10 days, and only then raise spend on the angle that wins. Search and email are set up next to catch repeat buyers.')],
 plan=[('Days 1 to 14','Audit and tracking','I read your site, ads and Search Console, fix tracking, and agree one number to move.'),
       ('Days 15 to 45','First fixes live','Priority pages rewritten, ad structure cleaned, and a small test budget running with weekly notes.'),
       ('Days 46 to 75','Scale what works','Budget moves toward the one or two angles that show real leads. Weak ones stop.'),
       ('Days 76 to 90','Review and next plan','A written review of what moved, what did not, and what I would do in the next 90 days.')],
 faq=[('How much does a digital marketing consultant in Mumbai cost?','It depends on scope, and I quote after a short call. I do not publish a fixed price because an audit, a monthly retainer and a team workshop are different jobs. Ad spend is paid by you directly to the platform.'),
      ('Is a freelancer or a consultant better for a Mumbai business?','A freelancer usually runs tasks you assign. A consultant sets the plan, picks the channels and says what to stop. I do the second, and I can also build and run parts of the work.'),
      ('Can you help my real estate project get better leads?','I can test it. My own Meta case study cut cost per lead from ₹732 to ₹511 with OTP verification, but that was one account over about five weeks. Your results will depend on your project, price and follow up speed.'),
      ('Do you only take Mumbai clients?','No. I work with businesses across India and abroad, remotely. Mumbai teams can also book an on-site session by agreement.'),
      ('What do you need from us to start?','Read access to your ad accounts, Analytics and Search Console, and one person who can approve changes quickly.'),
      ('Will I own my ad accounts and data?','Yes. I work inside your accounts and never hold them. If we stop, everything stays with you.')],
 limits=['I do not promise a ranking or a lead cost before seeing your account.','I do not run on-ground, print or outdoor campaigns.','I do not guarantee results in a fixed number of days.','My public proof comes from two case studies, and more brand work is still in progress.'],
)

DEEP['bengaluru'] = dict(
 label='Bengaluru',
 facts=[('4.6 Bn+ USD','raised by Bengaluru startups in 2025 across nearly 300 deals, the most of any Indian hub','Inc42 startup trends 2025',SRC_INC),
        ('15,800+','active startups in Bengaluru, about 95% of Karnataka\'s total','Tracxn via Analytics India Mag',SRC_TRX),
        ('480','monthly searches for "seo expert in bangalore", the strongest city phrase I tested','Google Keyword Planner, India',KPURL),
        ('4,000+','marketers I have trained, many of them on AI and automation','My training record','/services/best-digital-marketing-trainer-mentor-india/')],
 why=['Bengaluru is a market of founders and product teams. They are technical, short of time, and slow to trust a pitch that skips measurement. That suits how I work. I build my own tools, I write code, and I would rather show you a dashboard than a deck.',
      'One search finding matters here. People type "Bangalore" far more than "Bengaluru". Google shows about 480 monthly searches for "seo expert in bangalore" and about 210 each for "digital marketing consultant bangalore" and "performance marketing agency bangalore", while the "Bengaluru" spelling returned no data. So this page uses both spellings, but the plan favours the spelling buyers really use.'],
 kw=[('seo expert in bangalore','480','Services: SEO and AI search','Technical SEO for product and SaaS sites, with AI search checks'),
     ('digital marketing consultant bangalore','210','This page','Answer first, then proof and a booking link'),
     ('performance marketing agency bangalore','210','Services: performance marketing','I act as a consultant, not an agency, and say so plainly'),
     ('digital marketing freelancer bangalore','30','This page (FAQ)','Direct answer on freelancer versus consultant'),
     ('ai consultant bangalore','Under 10','Services: agentic AI','Agents for lead follow up and reporting, built with approvals')],
 plays=[('SaaS and product companies','Search brings buyers who already know the problem. I would map the questions a buyer asks before a trial, build pages for them, and track trial starts, not visits. Programmatic pages are possible, and I have built a WordPress plugin for that, but I only use it where each page has something real to say.'),
        ('Startups building with AI','Most teams here already use AI tools. The gap is usually the work around them: lead follow up, reporting, content checks. I build small agents with Claude and n8n for one job at a time, with approval steps and limits written down first, so a mistake stays small.'),
        ('Funded teams who need leads fast','Speed without tracking wastes money. Before any scale-up I set clean conversion events, a lead quality rule and a weekly review. Then I raise spend in steps, only while cost per qualified lead stays inside the limit we agreed.')],
 plan=[('Days 1 to 14','Measurement first','Events, UTMs and a simple dashboard so every lead has a known source.'),
       ('Days 15 to 45','Pages and first agent','Priority pages live. One automation shipped, for example lead alerts with a reply draft for a human to approve.'),
       ('Days 46 to 75','Paid tests','Small Meta and Google tests tied to qualified leads. Winners get budget, losers stop.'),
       ('Days 76 to 90','Handover review','Written results, the playbook, and a decision on what to scale.')],
 faq=[('Should I write Bangalore or Bengaluru on my site?','Use both where it reads naturally. People search "Bangalore" more often, but the official name is Bengaluru, and mixing them helps both people and search engines.'),
      ('Do you build AI agents for Bengaluru startups?','Yes, for narrow jobs such as lead follow up and reporting. I use Claude, n8n and code, and set approvals and limits before anything goes live.'),
      ('Can you work with my in-house team?','Yes. Many Bengaluru teams are small. I can sit beside them for a short project or run a team workshop, online or at your office.'),
      ('Are you an agency?','No. I work as an independent consultant, and I am open about which parts I do myself and which need a specialist.'),
      ('How do you handle SEO for a product with few pages?','I focus on a small set of pages that match buying questions, fix technical issues, and add structured data. I do not add thin pages to look bigger.'),
      ('How soon will I see results?','Search takes weeks to months. Paid tests show signals in 7 to 14 days. I will say what we can and cannot read at each point.')],
 limits=['I do not promise a ranking or a number of leads.','I do not replace a full engineering team for product work.','I do not publish AI generated pages in bulk without a human review.','My public proof comes from two case studies, and more brand work is still in progress.'],
)

DEEP['uae'] = dict(
 label='the UAE',
 facts=[('AED 42.2 Bn','UAE e-commerce market in 2025, about 15.7% of retail sales and forecast to pass 20% by 2030','EZDubai with Euromonitor',SRC_EZ),
        ('170','monthly searches for "seo consultant dubai", the strongest UAE phrase I tested','Google Keyword Planner, UAE',KPURL),
        ('50','monthly searches for "ai consultant dubai", still small but growing 67% year on year','Google Keyword Planner, UAE',KPURL),
        ('1.5 hours','time gap between the UAE and India, so most of the working day overlaps','Time zones','/services/')],
 why=['The UAE is a mature digital market with a mixed audience: residents from India, the Philippines, the Arab world, Europe and beyond. That changes how I plan. One English page rarely speaks to all of them, so audience and language are chosen per campaign, not assumed.',
      'Search demand is small but valuable. Google shows about 170 monthly searches for "seo consultant dubai", with top of page bids around ₹1,149 to ₹3,507 per click, which tells me advertisers pay heavily for this lead. "AI consultant dubai" has about 50 searches and is growing quickly. Because paid clicks are expensive, organic pages and AI search answers are a smart place to be present, and I would test paid search only after tracking is clean.'],
 kw=[('seo consultant dubai','170','Services: SEO and AI search','Dubai section on the SEO page, plus a technical and local audit offer'),
     ('ai consultant dubai','50','This page','Answer first, with agentic AI examples and honest limits'),
     ('digital marketing consultant dubai','30','This page','Short answer, proof, and a booking link'),
     ('geo consultant dubai','10','Services: GEO','Pages that AI assistants can quote, with clear entity data'),
     ('digital marketing consultant uae','10','This page','Covers Abu Dhabi, Sharjah and the wider UAE')],
 plays=[('Real estate and property','Buyers compare many developers and brokers across portals, search and social. I would track lead source down to the ad and the page, add a quick qualification step, and report cost per qualified lead, not cost per form fill. Claims about returns are regulated, so I keep copy factual and let you handle legal sign-off.'),
        ('Hospitality, retail and e-commerce','With e-commerce already about 15.7% of UAE retail, shoppers expect fast, clear pages. I would clean product and category pages, set up Google and Meta shopping feeds, and use email and WhatsApp for repeat buyers. Cart and checkout tracking come before any scale-up.'),
        ('Professional and B2B services','Decision makers here ask peers and AI assistants as well as Google. I would build a small set of pages that answer buying questions, add structured data, and check how AI tools describe your firm, then fix what they get wrong.')],
 plan=[('Days 1 to 14','Audit and audience','Tracking, site and ad review. We agree the audiences and languages worth testing.'),
       ('Days 15 to 45','Pages and tracking live','Priority pages updated, schema added, call and WhatsApp tracking working.'),
       ('Days 46 to 75','Controlled tests','Small paid tests only where tracking is clean, plus an AI search check on your brand.'),
       ('Days 76 to 90','Review and plan','Written review with costs, results and the next quarter plan.')],
 faq=[('Do you have an office in Dubai?','No. I work from India and serve UAE clients remotely, with calls scheduled in the Gulf working day. A visit can be agreed for a workshop.'),
      ('Can you work in Arabic?','I do not write Arabic copy. If your audience needs Arabic, I plan the structure and tracking, and a native editor writes the text.'),
      ('Is paid search worth it in Dubai?','It can be, but clicks are costly. Keyword Planner shows top of page bids above ₹1,000 for consultant phrases, so I test small and watch cost per qualified lead before scaling.'),
      ('Do you help with AI search visibility in the UAE?','Yes. I check how AI assistants describe your business, fix the pages and facts they rely on, and track what changes. Nobody can guarantee a mention.'),
      ('How do we pay and contract across countries?','We agree scope in writing first. Payment terms are set before work begins. Ad spend is paid by you to the platform.'),
      ('Which UAE cities do you cover?','All of them, because the work is remote. Dubai and Abu Dhabi are the most common.')],
 limits=['I do not write Arabic copy.','I do not give legal advice on advertising rules, so claims need your own legal check.','I do not promise rankings, AI mentions or lead costs.','My public proof comes from two case studies, and more brand work is still in progress.'],
)

DEEP['saudi-arabia'] = dict(
 label='Saudi Arabia',
 facts=[('99%','internet penetration at the start of 2025, with 33.9 million users','DataReportal Digital 2025',SRC_DR),
        ('34.1 M','active social media user identities in January 2025, about 99.6% of the population','DataReportal Digital 2025',SRC_DR),
        ('No data','for the English phrases I tested for Riyadh, Jeddah and Saudi consultants, so Arabic search is the open question','Google Keyword Planner, Saudi Arabia',KPURL),
        ('2.5 hours','time gap between Saudi Arabia and India, so calls fit the Indian afternoon','Time zones','/services/')],
 why=['Saudi Arabia is a near fully connected market, and the audience is young and mobile first. Social platforms reach almost everyone online, so paid social and short video usually matter earlier than search for a new brand.',
      'I will be plain about the data. In Google Keyword Planner, English phrases such as "seo consultant riyadh" or "digital marketing consultant saudi arabia" returned no usable volume. That does not mean no demand. It most likely means demand is in Arabic, or in other phrases I did not test. So I would not build a large English page set. I would start with a few strong pages, test Arabic phrases with a native speaker, and learn from real conversations before adding more.'],
 kw=[('digital marketing consultant riyadh','No data','This page','Kept to one strong English page, no thin copies'),
     ('seo consultant saudi arabia','No data','Services: SEO and AI search','Test with Arabic variants through a native editor'),
     ('digital marketing consultant jeddah','No data','This page (FAQ)','Covered by the Saudi-wide answer'),
     ('ai marketing saudi arabia','No data','This page','Agentic AI and AI search framing, checked by hand'),
     ('Arabic phrases','Not tested','Planned','To be researched with a native speaker before more pages')],
 plays=[('Retail and e-commerce','Apparel is the largest e-commerce category in the Kingdom, with spend also spreading into groceries, electronics and travel. I would set up product feeds, creative tests for Meta, Snapchat and TikTok placements, and repeat purchase flows by WhatsApp and email. Fast delivery and clear return terms matter in the copy.'),
        ('Services and clinics','Local trust drives bookings. I would improve Google Business Profiles, reviews, a simple Arabic and English booking page, and call and WhatsApp tracking. Medical and financial claims follow local rules, so your compliance team signs off on wording.'),
        ('Businesses entering the Kingdom','If you are new here, I would not build a big site first. I would test one offer in one city with a small budget, learn which language and platform converts, and expand only after real results.')],
 plan=[('Days 1 to 14','Research with a local editor','We confirm search language, audiences and platforms before any build.'),
       ('Days 15 to 45','One strong page and tracking','A single high quality page set, call and WhatsApp tracking, and creative tests.'),
       ('Days 46 to 75','Small paid tests','Budget on the platform and message that show real enquiries.'),
       ('Days 76 to 90','Review and expansion plan','What worked, what did not, and which city or language comes next.')],
 faq=[('Do you work in Arabic?','No. I plan structure, tracking and testing, and a native Arabic editor writes and checks the copy. I will not pretend otherwise.'),
      ('Why does this page say there is no search data?','Because the English phrases I tested showed none in Google Keyword Planner. I would rather say that than invent a number.'),
      ('Which platforms matter most in Saudi Arabia?','Social platforms reach almost every internet user, so I usually test Meta, Snapchat, TikTok and YouTube alongside search. The right mix depends on your audience.'),
      ('Can you help me enter the Saudi market?','I can plan and test one offer remotely. Company set-up, licensing and legal steps need local advisers.'),
      ('Do you do business with Riyadh and Jeddah clients?','Yes, remotely, with calls in the Indian afternoon.'),
      ('Can you guarantee results?','No. I can promise clean tracking, honest reporting and a clear decision at each review.')],
 limits=['I do not write Arabic copy.','I do not handle licensing, legal or compliance advice.','I do not promise rankings, AI mentions or lead costs.','My public proof comes from two case studies, and more brand work is still in progress.'],
)

DEEP['uk'] = dict(
 label='the UK',
 facts=[('£40.5 Bn','UK digital advertising spend in 2025, up 10% year on year','IAB UK Digital Adspend 2025',SRC_IAB),
        ('44%','of UK digital ad spend went to search in 2025, worth £17.9 Bn','IAB UK Digital Adspend 2025',SRC_IAB),
        ('67.8 M','internet users in the UK at the start of 2025','We Are Social Digital 2025',SRC_WAS),
        ('10','monthly searches for "seo consultant uk" and "seo consultant london", so this is a relationship market, not a search one','Google Keyword Planner',KPURL)],
 why=['The UK is a large and mature ad market, and most of that money goes to big platforms. A solo consultant from India will not win on volume. The reason a UK business would hire me is cost against skill, flexible hours, and the mix of marketing and AI automation under one person.',
      'The search data agrees. Phrases such as "seo consultant uk" and "seo consultant london" sit near 10 monthly searches in Keyword Planner, and "ai marketing consultant uk" showed no data. So this page is not about ranking for volume. It is a clear, trustworthy landing point for people who find me through LinkedIn, referrals or an AI assistant and want to check I am real.'],
 kw=[('seo consultant uk','10','Services: SEO and AI search','Short UK section, a clear audit offer'),
     ('seo consultant london','10','This page','Covered by the UK-wide answer'),
     ('ai marketing consultant uk','No data','This page','Framed around agentic AI and AI search'),
     ('digital marketing consultant manchester','Under 10','This page (FAQ)','Covered by the UK-wide answer'),
     ('geo consultant uk','No data','Services: GEO','Pages AI assistants can quote')],
 plays=[('Small and mid-size UK businesses','Many UK SMEs want agency quality without agency overhead. I would audit your site and ads, fix tracking and consent, and run a focused plan with a monthly written report. UK data rules matter, so consent and privacy settings are checked first.'),
        ('E-commerce and D2C brands','UK search is crowded and paid clicks are costly. I would look at feed quality, product pages and email flows before adding spend, because repeat customers are cheaper than new ones.'),
        ('Agencies needing extra capacity','If you run an agency and need a specialist for SEO, AI search or automation, I can work as a white-label partner under your brand, with a clear scope and a shared report format.')],
 plan=[('Days 1 to 14','Audit and compliance check','Tracking, consent, site and ad review, with a short written findings note.'),
       ('Days 15 to 45','Fixes and automation','Priority pages and one automation shipped, such as lead routing or reporting.'),
       ('Days 46 to 75','Tests','Small paid and content tests, measured against the agreed number.'),
       ('Days 76 to 90','Review','A written review and a decision on the next quarter.')],
 faq=[('Can you work with UK data and consent rules?','I work inside the tools your business already uses and follow your consent setup. I check tracking and consent first, and your own legal adviser decides the policy.'),
      ('How do calls work with the time difference?','The UK is about 4.5 to 5.5 hours behind India, so most calls run in the Indian afternoon, which is the UK morning.'),
      ('Why hire a consultant in India?','Cost against experience, flexible hours, and one person covering SEO, ads, AI search and automation. I am clear about what I do not cover.'),
      ('Can you work as a white-label partner for my agency?','Yes, with a written scope and your branding on the output.'),
      ('Do you invoice in pounds?','Terms are agreed in writing before work starts, including the currency.'),
      ('Is the UK search market worth chasing for this page?','Not for volume. I use it as a proof page for referrals and AI search, and I say so.')],
 limits=['I do not offer legal advice on UK data or advertising rules.','I do not promise rankings, AI mentions or lead costs.','I am not based in the UK and do not work on-site by default.','My public proof comes from two case studies, and more brand work is still in progress.'],
)

def deep_html(slug):
    d = DEEP.get(slug)
    if not d:
        return ''
    L = E(d['label'])
    why = ''.join(f'<p>{E(x)}</p>' for x in d['why'])
    return f'''<section class="deep">
<div class="skyrow rv">{sky(slug)}<p class="sq">Original artwork, not a real photo of {L}.</p></div>
<h2>The market, in numbers</h2>
{tiles(d['facts'])}
<h2>What this means for a business in {L}</h2>
{why}
<h2>Search phrases and the page that answers each</h2>
<p>Volumes are Google Keyword Planner averages, read on 1 December 2026. Small numbers are normal for consultant phrases, so I plan around the questions behind them.</p>
{kwtable(d['kw'])}
<h2>AI search and {L}</h2>
<p>{E(d.get('geo',''))}</p>
<h2>Three playbooks I would start with</h2>
{plays(d['plays'])}
<h2>The first 90 days</h2>
{timeline(d['plan'])}
<h2>Mistakes I would help you avoid</h2>
{limits(d.get('mistakes',[]))}
<h2>What I will not do</h2>
{limits(d['limits'])}
</section>'''

def deep_faq(slug):
    d = DEEP.get(slug)
    return d['faq'] if d else []

EXTRA = {
 'mumbai': dict(
  geo='More buyers now ask an AI assistant before they open Google. For a Mumbai business, the useful question is what the assistant says when someone asks for a provider like you. I would test a short list of real buyer questions, note which firms get named and why, and then fix the facts on your site, your profiles and your reviews that those answers lean on. Nothing here is guaranteed, but the checks are cheap and the fixes help ordinary search too.',
  mistakes=['Buying leads before a follow up process exists, so good leads go cold in hours.','Judging ads by cost per lead alone, when lead quality is what pays the bills.','Copying a competitor page word for word, which gives Google no reason to prefer yours.','Tracking only form fills, when many Mumbai enquiries arrive by call or WhatsApp.']),
 'bengaluru': dict(
  geo='Technical buyers in Bengaluru often research with AI tools first, then verify on a vendor site. That makes clear, factual pages worth more than clever ones. I would write product and service pages that state who it is for, what it does and what it does not, add structured data, and check how AI assistants summarise your company. If a summary is wrong, the fix is usually a plain correction on a page they already read.',
  mistakes=['Scaling ad spend before conversion events are clean, so the data cannot teach anything.','Publishing hundreds of near-identical pages and calling it programmatic SEO.','Adding an AI agent with no approval step, then finding it sent a wrong reply.','Using one spelling of the city name only, and missing the people who search the other.']),
 'uae': dict(
  geo='In the UAE, many professionals compare options by asking an AI assistant as well as Google. I would test buyer questions in English, note which firms are named, and trace each answer to the pages and profiles it likely reads. Then I would correct your facts, add clear service and location data, and keep a simple log of what changed. This is slow, honest work. It does not guarantee a mention.',
  mistakes=['Treating the UAE as one audience, when language and nationality change what works.','Paying for expensive consultant keywords before tracking can tell good leads from bad.','Leaving claims about returns or results unchecked by a legal adviser.','Ignoring WhatsApp, where many enquiries begin, in the tracking set-up.']),
 'saudi-arabia': dict(
  geo='AI assistants answer in Arabic as well as English in the Kingdom, and they may describe your business differently in each. I would test both languages with a native speaker, note the gaps, and fix the pages and profiles that feed those answers. I cannot promise a mention, and I will not check Arabic output without a native reviewer.',
  mistakes=['Translating English pages word for word, instead of writing for Saudi readers.','Starting with a big site, before knowing which phrases and platforms people use.','Running only search, when most of the audience spends its time on social platforms.','Skipping local review of medical, financial or regulated claims.']),
 'uk': dict(
  geo='A UK buyer who wants to check a consultant will often ask an AI assistant or look at LinkedIn first. So the useful work is making sure the facts about me and about your business are consistent and easy to quote: who, where, what, proof. For a UK client I run the same checks on your brand, fix what is wrong or thin, and keep a short change log.',
  mistakes=['Ignoring consent settings, so tracking data is incomplete or non-compliant.','Chasing high volume phrases that a large agency will always out-spend.','Hiring on price alone, without a clear scope and written reporting.','Treating AI search as a trick, instead of making facts clear and consistent.']),
}

for _k,_v in EXTRA.items():
    DEEP[_k].update(_v)

BUYER = {
 'mumbai': [('How do I get more real estate enquiries without wasting budget?','Start with lead checks and a fast call back. Then test creative and audiences in small steps, and judge by site visits.'),
            ('Should I hire an agency or a consultant in Mumbai?','If you need people to run many tasks daily, an agency fits. If you need a plan, a second opinion and a few hands on fixes, a consultant costs less.'),
            ('Why is my website not showing on Google for Mumbai searches?','Usually the page does not answer the question clearly, or it has no local signals. An audit shows which one it is.'),
            ('Is WhatsApp worth tracking?','Yes. Many Mumbai buyers message first and fill forms later, or never.'),
            ('How long before ads show results?','Signals appear in one to two weeks. A stable cost per lead usually needs four to six.')],
 'bengaluru': [('How do I get my first 100 trial users through search?','List the questions a buyer asks before a trial, write one honest page per question, and track trial starts from each.'),
               ('Where does AI help most in marketing for a small team?','In repeat work: lead alerts, draft replies, weekly reports and content checks, always with a human approval step.'),
               ('Is Google Ads or Meta better for a SaaS startup?','Search catches active demand and Meta creates it. I usually test search first and add Meta once tracking is clean.'),
               ('What should I measure besides traffic?','Trial starts, qualified leads, cost per qualified lead and the source of each.'),
               ('Can you review our current agency?','Yes. I can read the accounts, the reports and the tracking, and give you a short written view.')],
 'uae': [('How do I reach both Indian and Arab residents in the UAE?','Treat them as separate audiences. Test language, creative and platform for each, and read the results separately.'),
         ('Does Dubai SEO still matter with AI search?','Yes, because AI answers read the same pages. Clear facts and good structure help in both.'),
         ('What should I track for a Dubai property campaign?','Lead source, call and WhatsApp starts, qualification status and site visits.'),
         ('Can I run ads from India for the UAE market?','Yes. Targeting is set by location, and the ad account can stay in your company name.'),
         ('What if my audience speaks Arabic?','I plan structure and tests, and a native writer produces and checks the Arabic copy.')],
 'saudi-arabia': [('Where should a new brand start in Saudi Arabia?','One offer, one city and a small test budget on the platform where your buyer spends time.'),
                  ('Do I need an Arabic website?','Often yes. Test it with a native speaker before building a large site.'),
                  ('Which social platform should I test first?','It depends on your buyer. I usually test Meta and Snapchat or TikTok side by side with equal small budgets.'),
                  ('Can you manage ads for a Riyadh clinic?','I can plan and run ads and tracking, with your team approving every medical claim.'),
                  ('How do I know if there is demand?','Run a small paid test and watch enquiries, before spending on pages and content.')],
 'uk': [('Why would a UK firm hire a consultant in India?','For cost, flexible hours and one person who covers SEO, ads, AI search and automation.'),
        ('Is my tracking compliant with UK consent rules?','I check how your tools behave against your consent setup, and your legal adviser decides policy.'),
        ('Can an AI assistant describe my business correctly?','Often not at first. Clear, consistent facts across your site and profiles fix most gaps.'),
        ('Do you work with agencies?','Yes, as a white-label specialist with a written scope.'),
        ('What does a first month look like?','An audit, tracking fixes, a short findings note, and the first priority pages or automation.')],
}
for _k,_v in BUYER.items():
    DEEP[_k]['buyer']=_v
_old=deep_html
def deep_html(slug):
    h=_old(slug)
    d=DEEP.get(slug)
    if not d: return h
    b=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in d['buyer'])
    return h.replace('</section>',f'<h2>Questions people type before they call</h2>{b}</section>')

import deep2  # noqa
