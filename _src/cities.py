import html, json, os
import deep, widgets
from services import CALL, LI, shell, hero, deck, closing, SERVICES

# One page per tier 1 city. Each carries its own market angle, use cases and FAQ. Remote work is stated plainly.
CITIES = [
 dict(slug='mumbai', name='Mumbai', state='Maharashtra',
  intro='Mumbai is the most crowded market in India for marketing agencies, and that shapes what businesses here need. Finance, real estate, media, fashion and D2C brands all compete for the same audiences, so ad costs rise fast and generic campaigns lose money. I work remotely from India with Mumbai businesses that want a small, senior team of one: a clear plan, tracked leads and honest reports.',
  inds=[('Real estate','Lead quality matters more than lead count. In my Meta case study, real estate leads cost more than brand leads in the same account, so budgets and expectations are set per segment.'),('Finance and services','Compliance wording, trust pages and tracked enquiries come first, then Google Search and LinkedIn.'),('D2C and fashion','Creative testing on Meta, with product feeds and clear cost per purchase targets.')],
  cards=[('Consulting for crowded categories','Find the one angle your category has not claimed, then plan channels around it.'),('Performance marketing','Meta and Google campaigns tied to leads or sales, with a written media plan.'),('SEO for local and national search','Pages for the phrases Mumbai buyers type, plus AI search visibility.'),('Automation for fast follow up','Leads from ads reach your team with context within minutes.')],
  faq=[('Do you work with Mumbai businesses remotely?','Yes. I work from India with Mumbai clients by video calls and shared dashboards. A visit to your office can be agreed for a team session or workshop.'),('Why is digital marketing in Mumbai so expensive?','Many advertisers bid for the same audiences, and real estate and finance push costs up. A tight audience, good tracking and landing pages keep your cost per lead under control.')],
  near=['pune','ahmedabad','hyderabad']),
 dict(slug='delhi-ncr', name='Delhi NCR', state='Delhi, Gurugram and Noida',
  intro='Delhi NCR mixes government, education, real estate, B2B services and a large startup base across Delhi, Gurugram and Noida. Buyers here compare many providers before they call, so proof and speed of reply decide who wins. I work remotely from India with NCR businesses that want rankings, leads and clean tracking they can verify.',
  inds=[('B2B and SaaS','Longer sales cycles, so search, LinkedIn and email nurture work together, with leads scored before they reach sales.'),('Education and training','Course pages built for questions students ask, with fees shown. My AIM course page reached rank 1 on Google India this way.'),('Real estate and services','Project launches need fast, verified lead capture and a follow up routine.')],
  cards=[('Consulting for B2B and services','A plan that links search, ads and sales follow up into one funnel.'),('Performance marketing','Google Search and Meta lead campaigns with lead quality checks.'),('SEO and AI search','Answer-first pages and schema so you are cited by AI tools as well.'),('Automation and CRM','Lead routing, WhatsApp and email nurture across your sales team.')],
  faq=[('Can you work with Gurugram and Noida companies?','Yes. I serve the whole NCR remotely from India, including Gurugram and Noida. I can also run on-site sessions by agreement.'),('Do you help B2B companies in Delhi NCR generate leads?','Yes. I combine Google Search, LinkedIn, SEO and email follow up, and I track lead quality, not only lead volume.')],
  near=['mumbai','kolkata','ahmedabad']),
 dict(slug='bengaluru', name='Bengaluru', state='Karnataka',
  intro='Bengaluru is India\'s startup and software capital. Product teams here are technical, move fast and are often short of marketing time. That fits how I work: I build tools and automations myself, so I can set up tracking, landing pages and agents with your team and not only write a plan. I work remotely from India with Bengaluru companies.',
  inds=[('SaaS and startups','Programmatic SEO, product-led pages and tracked trials. I built my own WordPress plugin for bulk SEO pages.'),('Agentic AI and automation','First agents for lead follow up, reporting and content checks, with approvals before anything reaches a customer.'),('Education and edtech','Course funnels and AI search visibility, based on my AIM and Ads Mentor work.')],
  cards=[('Consulting for product teams','Positioning, channel mix and measurement set up with your team.'),('Agentic AI and automation','Agents built on Claude and n8n for one job at a time.'),('SEO and programmatic pages','Pages built from data, without thin content.'),('Rapid prototypes','A working prototype in 48 hours, a first draft in a week, final in 30 days.')],
  faq=[('Do you build AI agents for Bengaluru startups?','Yes. I build agents with Claude, n8n and code for jobs such as lead follow up and reporting, with approvals and limits set first.'),('Can you build a prototype for my startup?','Yes. My product development offer is a prototype in 48 hours, a first draft in a week and final work in 30 days, with dates confirmed in writing after the first call.')],
  near=['chennai','hyderabad','pune']),
 dict(slug='hyderabad', name='Hyderabad', state='Telangana',
  intro='Hyderabad has a large IT and services base, a strong pharma and healthcare sector, and a busy real estate market. Many firms here sell to other businesses or to families making large decisions, so trust and follow up matter more than clicks. I work remotely from India with Hyderabad businesses that want measurable lead generation and clear reports.',
  inds=[('Healthcare and pharma services','Local search, reviews, careful claims and tracked calls and appointment requests.'),('Real estate','Project launches, lead verification and quick sales follow up. OTP verified leads cut my cost per lead by 30% in my case study.'),('IT services and training','Search, LinkedIn and course funnels with clear fees and next steps.')],
  cards=[('Consulting for service businesses','Channels and budgets set around how your customers decide.'),('Performance marketing','Meta lead ads with OTP verification, plus Google Search.'),('Local and national SEO','Pages for Hyderabad searches and for the wider country.'),('Automation','WhatsApp and email follow up so no lead waits for a reply.')],
  faq=[('Do you run lead generation for Hyderabad real estate?','I can. My Meta case study shows how OTP verified leads moved cost per lead from ₹732 to ₹511 in about five weeks, with the limits written beside it.'),('Is your service available in Hyderabad in person?','The work is remote from India. On-site sessions can be agreed for team training or workshops.')],
  near=['bengaluru','chennai','mumbai']),
 dict(slug='chennai', name='Chennai', state='Tamil Nadu',
  intro='Chennai has a deep base of manufacturing, auto, healthcare, education and exporters, many of them family-run firms that are only now moving buying decisions online. For them, a clear website, good local search and simple lead tracking often matter more than advanced tactics. I work remotely from India with Chennai businesses that want practical steps and straight answers.',
  inds=[('Manufacturing and exporters','B2B search pages, catalogues that answer buyer questions and enquiry tracking.'),('Healthcare and clinics','Local SEO, appointment tracking and careful, compliant ad copy.'),('Education and coaching','Course pages with fees, FAQs and a clear next step.')],
  cards=[('Consulting for first-time digital buyers','A simple plan, a short list of fixes and no jargon.'),('Local and B2B SEO','Pages that match what buyers in Chennai and abroad search.'),('Performance marketing','Meta and Google campaigns with a written media plan.'),('Training for your team','Corporate sessions online or at your Chennai office.')],
  faq=[('Do you offer corporate training in Chennai?','Yes. Corporate sessions can run online or offline at your place, depending on the team and location.'),('Can you help a manufacturing company get export enquiries?','Yes. I build search pages for the questions overseas buyers ask, set up enquiry tracking and report what works.')],
  near=['bengaluru','hyderabad','kolkata']),
 dict(slug='pune', name='Pune', state='Maharashtra',
  intro='Pune combines IT, automotive and engineering firms with a very large student population. That creates two kinds of demand: companies that need B2B leads, and training and education brands that need to reach young learners. I work remotely from India with Pune businesses and also train marketers, so both sides are familiar.',
  inds=[('IT and engineering firms','Search and LinkedIn for B2B enquiries, with a clean path from click to sales call.'),('Education and training','Course pages and funnels for students. I have trained more than 4,000 marketers in live classes.'),('Startups','Lean tracking, landing pages and a first automation in weeks.')],
  cards=[('Consulting for B2B and education','A plan that fits your sales cycle and your buyer.'),('Training and mentoring','Live courses, one on one sessions and team workshops.'),('SEO and AI search','Pages built to rank and to be cited by AI tools.'),('Automation','Lead capture to follow up in one connected flow.')],
  faq=[('Do you train marketers in Pune?','Yes. You can join the live Ads Mentor or AI in Marketing courses online, or book a one on one or team session.'),('Do you work with Pune startups?','Yes. I help with tracking, landing pages, SEO and a first automation, and can build a prototype quickly.')],
  near=['mumbai','bengaluru','hyderabad']),
 dict(slug='kolkata', name='Kolkata', state='West Bengal',
  intro='Kolkata has a strong base of retail, education, healthcare and small and mid-sized businesses, many of which still win customers by word of mouth. Adding tracked search and social lead generation on top of that can grow a business without a large budget, provided the basics are set up correctly. I work remotely from India with Kolkata businesses.',
  inds=[('Retail and local services','Local search, Google Business Profile and WhatsApp enquiries with tracking.'),('Education and coaching','Course funnels with clear fees and a simple enquiry flow.'),('Healthcare','Appointment-focused local SEO and careful ad copy.')],
  cards=[('Consulting for small and mid-sized firms','Start with the basics: tracking, website and one good channel.'),('Local SEO','Be found for searches in your area and on AI answers.'),('Performance marketing','Small budgets, tested one change at a time.'),('Automation','WhatsApp and email replies that save your team hours.')],
  faq=[('Is digital marketing affordable for small businesses in Kolkata?','It can be. I start with tracking and one channel, test with a small budget and scale only what holds its cost per lead.'),('Do you offer one on one coaching?','Yes. Book an hour on Topmate and bring your account, your site or your questions.')],
  near=['delhi-ncr','chennai','mumbai']),
 dict(slug='ahmedabad', name='Ahmedabad', state='Gujarat',
  intro='Ahmedabad is a city of traders, manufacturers, exporters and fast-growing family businesses across textiles, chemicals, pharma and services. Buyers are price-aware and compare quickly, so clear pages, proof and a quick reply win enquiries. I work remotely from India with Ahmedabad businesses that want more qualified enquiries and clear reporting.',
  inds=[('Textiles, chemicals and exporters','Product and category pages for B2B search, catalogues and enquiry tracking.'),('Pharma and healthcare','Compliant content, local search and tracked enquiries.'),('Services and real estate','Lead generation with verification and fast follow up.')],
  cards=[('Consulting for trading and manufacturing firms','Turn your product range into pages buyers can find and trust.'),('B2B and export SEO','Search pages for the questions domestic and overseas buyers ask.'),('Performance marketing','Meta and Google lead campaigns with a media plan.'),('Automation','Enquiries routed to the right person with context.')],
  faq=[('Can you help an Ahmedabad manufacturer get B2B enquiries?','Yes. I build search pages around buyer questions, set up enquiry tracking and report what brings qualified leads.'),('Do you work with family businesses?','Yes. I keep plans simple, explain each step and share clear numbers each month.')],
  near=['mumbai','delhi-ncr','pune']),
]

def build(page, BASE, PERSON, AUTHOR, DATE='2026-12-01'):
    by = {c['slug']: c for c in CITIES}
    urls = []
    for c in CITIES:
        path = f'/digital-marketing-consultant-{c["slug"]}/'
        n = c['name']
        title = f'Digital Marketing Consultant in {n}: SEO, Ads and AI | KNR'
        desc = f'Digital marketing and agentic AI consultant for {n} businesses: SEO, Meta and Google ads, automation and training. Work done remotely from India, real proof shown.'
        h1 = f'Digital Marketing Consultant in {n}: SEO, Ads and AI With Real Proof'
        dek = f'I work with {n} businesses remotely from India: SEO, performance marketing, automation and training, with real numbers and the limits written next to them.'
        answer = f'I am Kailas (KNR) Nath R, a digital marketing and agentic AI consultant based in India. I work with businesses in {n} remotely by video call, and can run on-site sessions by agreement. I cover SEO, Meta and Google ads, marketing automation, agentic AI and training, and every service page shows real proof.'
        inds = ''.join(f'<li><b>{html.escape(a)}.</b> {html.escape(b)}</li>' for a, b in c['inds'])
        faq = c['faq'] + deep.deep_faq(c['slug']) + [('How do you work with clients outside your city?', 'From India, over video calls, shared dashboards and chat. Most digital marketing work needs your accounts and data, not a meeting room, so location does not slow it down.')]
        faq_html = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)
        svc = ''.join(f'<a href="/services/{s["slug"]}/">{html.escape(s["h1"].split(":")[0])}</a>' for s in SERVICES)
        near = ''.join(f'<a href="/digital-marketing-consultant-{x}/">{by[x]["name"]}</a>' for x in c['near'])
        main = f'''<main><div class="w"><div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / Digital marketing consultant in {html.escape(n)}</div>
{hero(['Consultant', n, 'Works remotely'], h1, dek, [('₹3.2 Cr+', 'ad budget managed in 5 years'), ('4,000+', 'marketers trained')])}
<div class="answer rv"><b>Short answer</b><p>{answer}</p></div>
{deck('What you get in ' + n, 'Four ways I help ' + n + ' businesses', c['cards'])}
<article class="sec prose" id="proof">
<h2>Digital marketing in {html.escape(n)}</h2>
<p>{html.escape(c['intro'])}</p>
{deep.deep_html(c['slug'])}
<h2>Where it applies</h2><ul>{inds}</ul>
<h2>Proof you can check</h2>
<p>Across five years I have managed more than ₹3.2 crore in ad budget. These two studies are shown in full.</p>
<ul><li><a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">Meta lead generation case study</a>: ₹77,406 spent, 143 leads, cost per lead from ₹732 to ₹511 after OTP verification.</li>
<li><a href="/blog/seo-case-study-rank-1-google-15-days/">SEO case study</a>: a new course site reached rank 1 on Google India in 15 days, for one low-volume query.</li></ul>
<p>More brand work is still in progress. Check back in a week or two.</p>
{widgets.tools('india', False)}
<h2>All services</h2><div class="chipl">{svc}</div>
<h2>Frequently asked questions</h2>
{faq_html}
<h2>Other cities</h2><div class="chipl">{near}</div>
</article>
{closing()}
{AUTHOR}</div></main>'''
        graph = [
            {"@type": "Service", "@id": BASE + path + "#service", "name": f'Digital marketing consulting for {n}', "serviceType": "Digital marketing and agentic AI consulting", "description": desc, "url": BASE + path, "areaServed": {"@type": "City", "name": n}, "provider": {"@id": BASE + "/#kailas"}, "availableChannel": {"@type": "ServiceChannel", "serviceUrl": CALL}},
            {"@type": "WebPage", "@id": BASE + path + "#webpage", "url": BASE + path, "name": title, "description": desc, "inLanguage": "en-IN", "dateModified": DATE, "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + path + "#service"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer", "h1"]}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services/"}, {"@type": "ListItem", "position": 3, "name": f'Digital marketing consultant in {n}'}]},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
            PERSON]
        os.makedirs(path.strip('/'), exist_ok=True)
        open(path.strip('/') + '/index.html', 'w', encoding='utf8').write(shell(page(title, desc, path, main, {"@context": "https://schema.org", "@graph": graph}, f'digital marketing consultant {n}, SEO consultant {n}, performance marketing {n}, AI consultant {n}', ptype='website')))
        urls.append(path)
    return urls


COUNTRIES = [
 dict(slug='uae', name='UAE', full='the United Arab Emirates', region='gulf', where='Dubai, Abu Dhabi and Sharjah', tz='The UAE is 1.5 hours behind India, so we share almost the whole working day.',
  intro='The UAE is one of the most competitive digital markets in the world. Dubai and Abu Dhabi businesses in real estate, hospitality, retail, finance and services all pay for the same audiences, and many serve a very mixed population that searches in English, Arabic and Hindi. A large part of the market is run by Indian professionals and founders, which makes a India-based consultant easy to work with.',
  inds=[('Real estate and property','Lead quality and speed of reply decide results. I set up lead verification, tracking and a follow up flow so the sales team sees which leads are real.'),('Hospitality, retail and e-commerce','Meta and Google campaigns with a clear cost per booking or order, and product or service pages that answer buyer questions.'),('Professional services and B2B','SEO and AI search visibility for firms that win work through search, referrals and LinkedIn.')],
  cards=[('AI search and GEO','Answer-first pages, FAQ schema and llms.txt so you are named in Google AI answers, ChatGPT and Perplexity.'),('Performance marketing','Meta and Google lead campaigns with a written media plan and honest reports.'),('Agentic AI and automation','First agents for lead follow up, reporting and content checks, with human approval.'),('Team training','Sessions for your marketing team, online at a time that suits the Gulf.')],
  faq=[('Do you work with UAE businesses from India?','Yes. I work remotely from India with clients in Dubai, Abu Dhabi and across the UAE, using video calls, shared dashboards and chat. The UAE is only 1.5 hours behind India.'),('Can you handle Arabic content?','Arabic copy should be written by a native speaker. I plan the structure, tracking and campaigns around it and work with your writer or translator.')],
  near=['saudi-arabia','oman','qatar']),
 dict(slug='saudi-arabia', name='Saudi Arabia', full='Saudi Arabia', region='gulf', where='Riyadh, Jeddah and the Eastern Province', tz='Saudi Arabia is 2.5 hours behind India, so calls fit easily in the Indian afternoon.',
  intro='Saudi Arabia is the largest economy in the Gulf, and Vision 2030 is pushing growth in tourism, entertainment, retail, logistics and technology. New businesses are appearing quickly, and many are building their first serious online presence. That creates demand for search visibility, performance marketing and automation done properly from the start. I work remotely from India with Saudi businesses and agencies.',
  inds=[('Tourism, entertainment and hospitality','Seasonal demand, booking pages and campaigns that are tracked down to the booking.'),('Retail and e-commerce','Product feeds, Meta and Google campaigns and a clear cost per order target.'),('Startups and technology','Landing pages, SEO and a first automation set up in weeks.')],
  cards=[('AI search and SEO','Pages built to rank and to be cited by AI tools, with clean structure for Arabic and English versions.'),('Performance marketing','Meta, Google and YouTube campaigns tied to leads or sales.'),('Agentic AI and automation','Agents and workflows for follow up and reporting, with approvals.'),('Training for marketing teams','Online sessions on ads, SEO and AI, planned around Saudi working hours.')],
  faq=[('Do you work with Saudi companies?','Yes, remotely from India. Saudi Arabia is 2.5 hours behind India, and I schedule calls to fit your week, including the Sunday to Thursday working pattern.'),('Do you offer Arabic marketing?','Arabic copy should come from a native speaker. I handle the plan, tracking, campaign structure and reporting around your Arabic content.')],
  near=['uae','qatar','oman']),
 dict(slug='oman', name='Oman', full='Oman', region='gulf', where='Muscat, Salalah and Sohar', tz='Oman is 1.5 hours behind India, so we share most of the working day.',
  intro='Oman\'s market is smaller than its neighbours, which means a good local search presence and a well run campaign can stand out quickly. Under Oman Vision 2040, sectors such as tourism, logistics, manufacturing and services are growing. Many Omani businesses are family-owned and are moving more of their buying and selling online. I work remotely from India with companies in Muscat and across Oman.',
  inds=[('Tourism and hospitality','Local search, bookings and campaigns for visitors from the Gulf and abroad.'),('Trading, logistics and manufacturing','B2B search pages, catalogues and enquiry tracking.'),('Retail and services','Google Business Profile, WhatsApp enquiries and simple lead tracking.')],
  cards=[('Local SEO and AI search','Be found for searches in Muscat and across Oman, and in AI answers.'),('Performance marketing','Small budgets tested one change at a time.'),('Automation','WhatsApp and email follow up so enquiries do not wait.'),('Training','Corporate sessions online, built around your accounts.')],
  faq=[('Do you work with Omani businesses?','Yes, remotely from India. Oman is 1.5 hours behind India, so scheduling is simple.'),('Is a smaller market worth investing in?','Often yes. Competition for local search is lower, so a well built page can rank and bring enquiries with a modest budget. I share real numbers and limits before you spend.')],
  near=['uae','saudi-arabia','qatar']),
 dict(slug='qatar', name='Qatar', full='Qatar', region='gulf', where='Doha and Lusail', tz='Qatar is 2.5 hours behind India, so calls fit easily in the Indian afternoon.',
  intro='Qatar has a small, wealthy and highly connected market centred on Doha. Real estate, hospitality, education, healthcare and professional services are the main sectors, and a large Indian community lives and works there. Buyers compare options online and expect a polished experience, so tracking, page quality and fast follow up matter. I work remotely from India with Qatar businesses.',
  inds=[('Real estate and property','Verified leads, tracked enquiries and quick follow up.'),('Education and healthcare','Search visibility, trusted content and careful ad copy.'),('Professional services','SEO and AI search visibility for firms that win through search and referrals.')],
  cards=[('AI search and SEO','Structured pages that Google and AI tools can understand and cite.'),('Performance marketing','Meta and Google campaigns with lead quality checks.'),('Agentic AI','A first agent for one repeating job, with approvals.'),('Training','Online team sessions on ads, SEO and AI.')],
  faq=[('Do you work with Qatar companies?','Yes, remotely from India. Qatar is 2.5 hours behind India.'),('Can you help with both English and Arabic search?','I plan the structure and tracking for both. Arabic copy should be written by a native speaker, and I work with your writer.')],
  near=['uae','saudi-arabia','oman']),
 dict(slug='uk', name='UK', full='the United Kingdom', region='uk', where='London, Manchester, Birmingham and across the UK', tz='The UK is 4.5 to 5.5 hours behind India, so calls run in the Indian afternoon and evening.',
  intro='UK businesses, especially small and mid-sized ones, are under pressure to do more marketing with less budget, and many are looking at AI to help. They also care about clear pricing, privacy rules and honest reporting. I work remotely from India with UK companies, agencies and founders, and set work up so it respects GDPR and your internal approvals.',
  inds=[('Small and mid-sized businesses','A practical plan, tracking you can verify and one or two channels done well.'),('Agencies','A senior pair of hands for SEO, paid media, automation or AI work you can resell, with clear scopes.'),('E-commerce and SaaS','Search, paid social and automation tied to revenue, with AI search visibility.')],
  cards=[('AI search and GEO','Answer-first pages, schema and llms.txt for visibility in AI answers.'),('Performance marketing','Meta and Google campaigns with a written media plan.'),('Agentic AI and automation','Workflows and agents with approvals, logs and clear limits.'),('Training','Online sessions for teams, scheduled for UK hours.')],
  faq=[('Do you work with UK clients from India?','Yes. I work remotely, and calls are scheduled in the Indian afternoon and evening, which is morning and afternoon in the UK.'),('How do you handle data and privacy?','I use your own accounts so you keep ownership, ask for the minimum access needed, and set up consent and tracking to match your privacy policy. You should check specific legal requirements with your own adviser.')],
  near=['usa','uae']),
 dict(slug='usa', name='USA', full='the United States', region='us', where='New York, California, Texas and across the US', tz='The US East Coast is 10.5 hours behind India, so calls are in the Indian evening or early morning.',
  intro='The US is the largest and most competitive digital market, and most American businesses already have agencies and in-house teams. A remote consultant from India is most useful for a specific job: a one-off audit, an AI search or GEO plan, an automation build, a prototype, or extra senior capacity for an agency. I work remotely from India with US startups, agencies and small businesses on that basis.',
  inds=[('Startups and SaaS','Programmatic SEO, GEO and automation built quickly, with prototypes in days.'),('Agencies','White-label style support for SEO, paid media and AI workflows, with clear scopes and handover.'),('Small businesses','Practical audits, tracking fixes and a short list of actions in order of impact.')],
  cards=[('AI search and GEO audit','Where you appear in Google AI answers, ChatGPT and Perplexity, and what to fix.'),('Performance marketing support','Meta and Google account reviews and campaign builds.'),('Automation and agents','n8n and Claude workflows for follow up and reporting.'),('Rapid prototype','A working prototype in 48 hours, a first draft in a week.')],
  faq=[('Can you work US hours?','The time difference is large, so I work in the Indian evening for calls and share written updates and recordings for the rest. Most work does not need live meetings.'),('What jobs suit a remote consultant in India?','Audits, GEO and SEO plans, automation builds, prototypes and extra capacity for agencies. These are projects with a clear scope and handover.')],
  near=['uk','uae']),
]

def build_countries(page, BASE, PERSON, AUTHOR, DATE='2026-12-01'):
    by = {c['slug']: c for c in COUNTRIES}
    urls = []
    for c in COUNTRIES:
        path = f'/digital-marketing-consultant-{c["slug"]}/'
        n = c['name']
        nm = 'the ' + n if n in ('UK', 'UAE', 'USA') else n
        title = f'AI and Digital Marketing Consultant for {nm} | KNR'
        desc = f'SEO, AI search (GEO), performance marketing, agentic AI and training for {nm} businesses. Remote from India, with real proof and honest limits. Book a free call.'
        h1 = f'AI and Digital Marketing Consultant for {nm}: Remote, With Real Proof'
        dek = f'I work with businesses in {c["full"]} from India: AI search, SEO, performance marketing, automation and training. {c["tz"]}'
        answer = f'I am Kailas (KNR) Nath R, a digital marketing and agentic AI consultant based in India. I work remotely with businesses in {c["full"]}, including {c["where"]}. I cover AI search and SEO, Meta and Google ads, automation, agentic AI and training. I have managed more than ₹3.2 crore in ad budget over five years. {c["tz"]}'
        inds = ''.join(f'<li><b>{html.escape(a)}.</b> {html.escape(b)}</li>' for a, b in c['inds'])
        faq = c['faq'] + deep.deep_faq(c['slug']) + [('How do we work together from different countries?', 'Over video calls, shared dashboards and chat, using your own accounts so you keep ownership. I send written updates and a monthly report, and I tell you plainly what is not working.'), ('Do you have a local office or team in ' + nm + '?', 'No. I work from India. For most digital marketing work that does not matter, because the work is done in your accounts and data. If you need people on the ground, I will say so.')]
        faq_html = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)
        svc = ''.join(f'<a href="/services/{s["slug"]}/">{html.escape(s["h1"].split(":")[0])}</a>' for s in SERVICES)
        near = ''.join(f'<a href="/digital-marketing-consultant-{x}/">{by[x]["name"]}</a>' for x in c['near']) + '<a href="/services/">All services</a><a href="/digital-marketing-consultant-mumbai/">India cities</a>'
        main = f'''<main><div class="w"><div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / Consultant for {html.escape(nm)}</div>
{hero(['Consultant', n, 'Works remotely'], h1, dek, [('₹3.2 Cr+', 'ad budget managed in 5 years'), ('4,000+', 'marketers trained')])}
<div class="answer rv"><b>Short answer</b><p>{answer}</p></div>
{deck('What you get in ' + nm, 'Four ways I help ' + nm + ' businesses', c['cards'])}
<article class="sec prose" id="proof">
<h2>Digital marketing for {html.escape(nm)} businesses</h2>
<p>{html.escape(c['intro'])}</p>
{deep.deep_html(c['slug'])}
<h2>Where it applies</h2><ul>{inds}</ul>
<h2>Proof you can check</h2>
<p>Across five years I have managed more than ₹3.2 crore in ad budget. These two studies are shown in full, with their limits.</p>
<ul><li><a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">Meta lead generation case study</a>: ₹77,406 spent, 143 leads, cost per lead from ₹732 to ₹511 after OTP verification.</li>
<li><a href="/blog/seo-case-study-rank-1-google-15-days/">SEO case study</a>: a new course site reached rank 1 on Google India in 15 days, for one low-volume query.</li></ul>
<p>More brand work is still in progress. Check back in a week or two.</p>
{widgets.tools(c['slug'], True)}
<h2>All services</h2><div class="chipl">{svc}</div>
<h2>Frequently asked questions</h2>
{faq_html}
<h2>Also see</h2><div class="chipl">{near}</div>
</article>
{closing()}
{AUTHOR}</div></main>'''
        graph = [
            {"@type": "Service", "@id": BASE + path + "#service", "name": f'Digital marketing and AI consulting for {n}', "serviceType": "Digital marketing and agentic AI consulting", "description": desc, "url": BASE + path, "areaServed": {"@type": "Country", "name": n}, "provider": {"@id": BASE + "/#kailas"}, "availableChannel": {"@type": "ServiceChannel", "serviceUrl": CALL}},
            {"@type": "WebPage", "@id": BASE + path + "#webpage", "url": BASE + path, "name": title, "description": desc, "inLanguage": "en", "dateModified": DATE, "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + path + "#service"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer", "h1"]}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services/"}, {"@type": "ListItem", "position": 3, "name": f'Consultant for {nm}'}]},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
            PERSON]
        os.makedirs(path.strip('/'), exist_ok=True)
        open(path.strip('/') + '/index.html', 'w', encoding='utf8').write(shell(page(title, desc, path, main, {"@context": "https://schema.org", "@graph": graph}, f'digital marketing consultant {n}, AI marketing consultant {n}, SEO consultant {n}, GEO consultant {n}, agentic AI consultant {n}', ptype='website'), region=c['region']))
        urls.append(path)
    return urls
