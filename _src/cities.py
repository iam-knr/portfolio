import html, json, os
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
        faq = c['faq'] + [('How do you work with clients outside your city?', 'From India, over video calls, shared dashboards and chat. Most digital marketing work needs your accounts and data, not a meeting room, so location does not slow it down.')]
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
<h2>Where it applies</h2><ul>{inds}</ul>
<h2>Proof you can check</h2>
<p>Across five years I have managed more than ₹3.2 crore in ad budget. These two studies are shown in full.</p>
<ul><li><a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">Meta lead generation case study</a>: ₹77,406 spent, 143 leads, cost per lead from ₹732 to ₹511 after OTP verification.</li>
<li><a href="/blog/seo-case-study-rank-1-google-15-days/">SEO case study</a>: a new course site reached rank 1 on Google India in 15 days, for one low-volume query.</li></ul>
<p>More brand work is still in progress. Check back in a week or two.</p>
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
