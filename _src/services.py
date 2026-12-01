import html, json, os

CALL = 'https://topmate.io/iamknr'
LI = 'https://linkedin.com/in/iamknr/'

def pf(items):
    return '<div class="pfs">' + ''.join(f'<div class="pf"><b>{a}</b><span>{b}</span></div>' for a, b in items) + '</div>'

def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in items) + '</ol>'

SERVICES = []

# 1. SEO
SERVICES.append(dict(
    slug='seo-consultant-india', crumb='SEO consultant in India', tag='SEO',
    title='SEO Consultant in India: AI-Assisted SEO With Real Proof | KNR',
    desc='SEO consultant in India with a live case study: a new page reached rank 1 on Google India in 15 days. AI-assisted SEO, schema and AI search visibility. Limits shown.',
    kw='SEO consultant in India, SEO services in India, AI SEO consultant India, SEO expert India, GEO consultant India, AI search optimisation India, programmatic SEO India',
    h1='SEO Consultant in India: Rankings I Can Show You',
    dek='I plan, build and measure SEO for new sites and live brands. The proof below is from a course site that went from nothing to rank 1 on Google India in 15 days, with the limits written next to it.',
    answer='I am an SEO consultant in India who works one query at a time. On a brand new course site with Domain Authority 0, a page reached #1 on Google India for "vibe marketing course in india" 15 days after launch, and Google\'s AI answer named the course first. That is one low-volume query, so it is a strong test and not a promise. I use the same method for this site.',
    card='Rank 1 in 15 days on a new site, plus AI search visibility. Real numbers and real limits.',
    body=lambda: (
        '<h2>What I do in SEO</h2><ul>'
        '<li><b>Query research.</b> I pick the phrases people really type, read the pages that rank today, and decide where a better page can win. I use Semrush and Search Console data, not guesses.</li>'
        '<li><b>Page builds.</b> Answer in the first sentence, the fee or price shown, tables, FAQs, and a clear next step. Most pages that fail are missing one of these.</li>'
        '<li><b>Technical set up.</b> Schema markup, sitemap, robots rules, internal links, speed and Bing Webmaster Tools along with Google.</li>'
        '<li><b>AI search visibility.</b> Short direct answers, FAQ schema, an llms.txt file and open access for AI crawlers, so ChatGPT, Gemini and Perplexity can read and cite the page.</li>'
        '<li><b>Programmatic SEO.</b> Pages built in bulk from data without thin content, using my own WordPress plugin. Read <a href="/blog/programmatic-seo-wordpress-plugin-big-seo-programmatic/">how Big SEO Programmatic works</a>.</li></ul>'
        '<h2>Proof 1: AIM, a new site that reached rank 1</h2>'
        '<p>AI in Marketing (AIM) is a live AI marketing course by Adsmentor. I ran the SEO behind the scenes on a launch of two pages, a course page and a blog post. The target was one low-competition query.</p>'
        + pf([('#1', 'Google India, "vibe marketing course in india"'), ('15 days', 'From launch to first place'), ('DA 0', 'Domain Authority at launch'), ('Day 10', 'Google AI answer began naming the course')])
        + tbl(['Date (2026)', 'What happened'], [
            ['14 Nov', 'Two pages went live: a course page and a blog post.'],
            ['24 Nov', 'Google\'s AI answer began naming the course.'],
            ['27 Nov', 'The blog post ranked second. The course page did not show.'],
            ['28 Nov', 'I rebuilt the title, answer, fee table, tools, trainers and FAQs on the course page.'],
            ['29 Nov', 'The course page ranked first. The blog post was also on page one.']])
        + '<div class="note"><b>The limits.</b> One query, low volume, low competition, and a Google core update was rolling out at the same time. I treat this as a strong test, not a guarantee. The full workflow is in the <a href="/blog/seo-case-study-rank-1-google-15-days/">SEO case study</a>.</div>'
        '<h2>Proof 2: this site</h2>'
        '<p>I built iamknr.in with the same method. It has 17 long articles, Article, FAQ, Breadcrumb and Person schema, a sitemap with images, an llms.txt file and a robots file that lets search and AI crawlers in. When I checked Google India on 1 December 2026, this site was the first organic result for "digital marketing and agentic ai consultant in india". Results change by location and by day, so check it yourself.</p>'
        '<h2>Proof 3: client SEO in progress</h2>'
        '<p>More brand work is still in progress, including SEO for other brands. I will add results here once they are real. Check back in a week or two.</p>'
        '<h2>AIM articles on this topic</h2><p>These are on aiinmarketing.in and come from the same work.</p>'
        + '@@AIMLIST@@'
        '<h2>How an SEO engagement runs</h2>'
        + steps([('Audit.', 'Week one. Tracking, indexing, current rankings, top competitors, and a list of fixes in order of impact.'), ('Plan.', 'A short list of target queries, one page per query, with the reason for each.'), ('Build.', 'Pages, schema, internal links and submission to Google and Bing.'), ('Measure.', 'A monthly report from Search Console and Bing data. What moved, what did not, and what we do next.')])
        + '<p>I do not guarantee rank 1. Nobody honest can. What I promise is a clear plan, real data, and a report that shows the bad weeks too.</p>'),
    faq=[
        ('What does an SEO consultant in India do?', 'An SEO consultant finds the phrases your buyers search, builds or fixes pages to answer them, sets up the technical side, and reports what moved. I also work on visibility in AI answers from Google, ChatGPT and Perplexity.'),
        ('How long does SEO take?', 'A new page on a new site can move in weeks for a low-competition query, as the AIM test showed. Harder phrases take months. I give a range after reading the results already on page one.'),
        ('Do you guarantee rank 1 on Google?', 'No. Rankings depend on competition, your site and Google. I show the work, the data and the limits instead of a promise.'),
        ('Do you work on AI search and GEO?', 'Yes. I write answer-first pages, add FAQ schema, publish an llms.txt file and keep AI crawlers allowed. It is the same work that helped the AIM course get named in Google\'s AI answer.'),
        ('Do you use AI to write the content?', 'AI drafts and a person checks every claim. Content rules, such as stating only facts we can verify, are set before writing starts.'),
        ('How much does SEO cost?', 'It depends on the number of pages, competition and how much is technical. I give a written scope after a short call. Book a free call to start.')],
    related=['digital-marketing-consultant-india', 'agentic-ai-consultant-india', 'digital-marketing-training-india'],
    blogs=[('SEO case study: rank 1 in 15 days', 'seo-case-study-rank-1-google-15-days'), ('AI landing page development', 'ai-landing-page-development'), ('Programmatic SEO on WordPress', 'programmatic-seo-wordpress-plugin-big-seo-programmatic')],
    service_type='SEO consulting'))

# 2. Digital marketing consultant
SERVICES.append(dict(
    slug='digital-marketing-consultant-india', crumb='Digital marketing consultant in India', tag='Consulting',
    title='Digital Marketing Consultant in India: All My Proof in One Page | KNR',
    desc='Digital marketing consultant in India with 7+ years. Meta and Google ads, SEO, tracking and AI. Real case studies, products I built and what I can and cannot do.',
    kw='digital marketing consultant in India, freelance digital marketing consultant India, digital marketing expert India, digital marketing strategy consultant, hire digital marketing consultant India',
    h1='Digital Marketing Consultant in India: All the Proof in One Place',
    dek='I plan and run paid ads, SEO and tracking for brands in India, and I build the tools myself. This page lists what I can show you, with numbers.',
    answer='I am Kailas (KNR) Nath R, a digital marketing consultant in India with 7+ years of experience. I run Meta and Google ads, SEO, tracking and reporting for enterprise and retail brands, and I teach marketers for a living. Below you will find two real case studies with spend and results, products I built, and the exact way I work with a new client.',
    card='Every proof I can show: case studies, tools I built, training and the way I work.',
    body=lambda: (
        '<h2>The proof, at a glance</h2>'
        + pf([('7+ years', 'In digital marketing'), ('4,000+', 'Marketers trained in live classes'), ('₹33 Cr+', 'Media spend managed by the Ads Mentor trainers together'), ('2 case studies', 'With real numbers and limits')])
        + '<h2>Case study 1: Meta lead generation</h2>'
        '<p>An animation studio in India. Meta Ads for lead generation from August to 24 November 2026: ₹77,406 spent, 143 leads. After moving to OTP verified leads on 19 October, cost per lead fell from ₹732 to ₹511 in about five weeks, a 30% drop. Brands and product companies reached ₹421 per lead and real estate stayed higher at ₹691. August was bad at ₹1,860 per lead, and I show it. Read the <a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">full Meta case study</a> or my <a href="/services/performance-marketing-consultant-india/">performance marketing page</a>.</p>'
        '<h2>Case study 2: SEO</h2>'
        '<p>A new course site with Domain Authority 0 reached #1 on Google India for one query in 15 days. One low-volume query and a core update at the same time, so I call it a strong test. Read the <a href="/blog/seo-case-study-rank-1-google-15-days/">full SEO case study</a> or the <a href="/services/seo-consultant-india/">SEO page</a>.</p>'
        '<h2>Tools I built</h2><ul>'
        '<li><a href="/blog/adcheck-meta-ad-rejection-checker-chrome-extension/">AdCheck</a>, a free Chrome extension that flags Meta ad wording likely to be rejected.</li>'
        '<li><a href="/blog/programmatic-seo-wordpress-plugin-big-seo-programmatic/">Big SEO Programmatic</a>, a WordPress plugin with 100+ active installs.</li>'
        '<li><a href="/blog/backstep-updates-wordpress-plugin-rollback/">Backstep Updates</a>, a free WordPress plugin that rolls back bad plugin updates.</li>'
        '<li><a href="/blog/shika-ai-desktop-buddy-hobby-project/">Shika AI</a>, a desktop buddy with offline voice typing.</li>'
        '<li>Dealfox AI CRM, which I founded.</li></ul>'
        '<h2>Teaching and the book</h2>'
        '<p>I am co-founder of Ads Mentor and teach live classes. I wrote the book <a href="https://books.iamknr.in/" rel="noopener">The Ad Account Nobody Shows You</a>, with 160+ screenshots and 75 step by step chapters on paid social. See my <a href="/services/digital-marketing-training-india/">training page</a>.</p>'
        '<h2>What I work on</h2><ul>'
        '<li>Meta, Google, LinkedIn, programmatic and marketplace ads.</li>'
        '<li>Tracking first: Google Tag Manager, GA4, conversion events and clean reports.</li>'
        '<li>SEO and AI search visibility.</li>'
        '<li>Automation and AI agents for the repeat work. See <a href="/services/marketing-automation-services-india/">marketing automation</a> and <a href="/services/agentic-ai-consultant-india/">agentic AI</a>.</li></ul>'
        '<h2>How we would start</h2>'
        + steps([('Free call.', 'You tell me the goal, the budget and what you tried. I tell you honestly if I can help.'), ('Audit.', 'I check tracking, accounts, pages and past results before touching anything.'), ('Plan and trial.', 'A written scope, a monthly report format and a short paid trial.'), ('Run and report.', 'Monthly report with the good and the bad, and a clear next step.')])
        + '<p>Not sure how to choose? Read the <a href="/blog/best-digital-marketing-consultant-in-india/">buyer\'s guide to digital marketing consultants in India</a>. It lists what to ask for, even if you hire someone else.</p>'),
    faq=[
        ('What does a digital marketing consultant in India do?', 'A consultant sets the plan, picks the channels, checks the tracking, runs or supervises the ads and SEO, and reports results against your goal. A good one also tells you what to stop.'),
        ('What does a digital marketing consultant cost in India?', 'It depends on scope, not on a fixed rate. Ask for a written scope, a report format and a short paid trial. I give a scope after a free call.'),
        ('Can you show real results?', 'Yes. There is a Meta lead generation case study with real spend and cost per lead, and an SEO case study with a rank 1 result. Both show their limits.'),
        ('Which channels do you work on?', 'Meta, Google Search, YouTube, LinkedIn, programmatic and marketplace ads, plus SEO, tracking and automation.'),
        ('Do you work with small businesses?', 'Yes, if there is a clear goal and a budget that can test it. I will say so if the budget is too small to learn from.'),
        ('How do I start?', 'Book a free call on Topmate or message me on LinkedIn with your goal.')],
    related=['performance-marketing-consultant-india', 'seo-consultant-india', 'marketing-automation-services-india'],
    blogs=[('Best digital marketing consultant in India: buyer\'s guide', 'best-digital-marketing-consultant-in-india'), ('Meta lead generation case study', 'meta-lead-generation-case-study-otp-verified-leads'), ('AI in advertising on Meta and Google', 'ai-in-advertising-meta-google-ads')],
    service_type='Digital marketing consulting'))

# 3. Performance marketing
SERVICES.append(dict(
    slug='performance-marketing-consultant-india', crumb='Performance marketing consultant in India', tag='Ads',
    title='Performance Marketing Consultant in India: Meta and Google Ads | KNR',
    desc='Performance marketing and media planning in India. A real brief: Meta lead ads for an animation studio, ₹77,406 spent, 143 leads, cost per lead down 30%. Plan and limits shown.',
    kw='performance marketing consultant India, performance marketing services India, Meta ads consultant India, Google ads consultant India, media planning India, lead generation ads India, paid ads consultant India',
    h1='Performance Marketing Consultant in India: A Real Brief, With the Numbers',
    dek='Meta and Google ads built on a media plan, tracked to the lead, and reported with the bad months included. The brief below is a real account.',
    answer='I run performance marketing for brands in India on Meta and Google, with a written media plan before any spend. In one real account, an animation studio, I spent ₹77,406 from August to 24 November 2026 for 143 Meta reported leads. After moving to OTP verified leads, cost per lead fell 30%, from ₹732 to ₹511. August was the worst month at ₹1,860 per lead, and it is in the table.',
    card='A real brief with spend, leads and cost per lead, and how I plan media.',
    body=lambda: (
        '<h2>The brief: an animation studio</h2>'
        '<p>The client is an animation studio in India. The goal was lead generation from two groups: brands and product companies, and real estate. I run its Meta Ads, and the Google Search campaigns, through Big Stone Agency. All ads run in India only.</p>'
        + pf([('₹77,406', 'Meta spend, Aug to 24 Nov 2026'), ('143', 'Leads reported by Meta'), ('₹732 to ₹511', 'Cost per lead on OTP campaigns, 30% lower'), ('₹421', 'Cost per lead for brands in the last 7 days')])
        + tbl(['Period', 'Spend', 'Leads', 'Cost per lead', 'What happened'], [
            ['July', '₹8,517', '13', '₹655', 'First agency campaigns, live from 23 July'],
            ['August', '₹18,601', '10', '₹1,860', 'Testing. One campaign spent ₹5,543 and got no leads.'],
            ['September', '₹18,306', '73', '₹251', 'Website leads at ₹127, form leads at ₹542'],
            ['October (from 19th)', '₹21,975', '30', '₹733', 'OTP verified campaigns started'],
            ['November (1 to 24)', '₹18,524', '30', '₹617', 'Cost per lead falling'],
            ['Last 7 days', '₹6,134', '12', '₹511', 'Lowest so far on OTP campaigns']])
        + '<div class="note"><b>Read it fairly.</b> The studio\'s own ads from January to June cost ₹144 per lead. That number is an unverified form lead. Ours since 19 October is a verified phone number. They answer different questions. Ads Manager also cannot show lead quality, which lives in the client\'s CRM. Details are in the <a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">full case study</a>.</div>'
        '<h2>How I plan media</h2>'
        '<p>A media plan is a written answer to four questions: who we want, where they are, how much we spend to learn, and what makes us stop or scale. For this brief it looked like this.</p>'
        + steps([('Split audiences.', 'Brands and product companies and real estate buy for different reasons, so each got its own lead campaign. That is how we saw ₹421 against ₹691.'), ('Set the lead rule first.', 'We moved from cheap form leads to OTP verified leads, because a lead nobody can call is not a lead.'), ('Spend to learn, then decide.', 'Small budgets per audience, a clear read after a fixed window, and a stop or scale call for each campaign.'), ('Scale the stronger one.', 'The weaker audience is paused or reduced, and the stronger one gets more of the budget. Creatives move to 4:5 for the feed.'), ('Match search to pages.', 'On Google Search the plan moves to one industry and one service per campaign, each with its own landing page.')])
        + '<h2>What I run</h2><ul>'
        '<li><b>Meta ads:</b> lead generation, OTP verified leads, retargeting, creative testing.</li>'
        '<li><b>Google ads:</b> Search by service, Demand Gen with video, YouTube.</li>'
        '<li><b>LinkedIn, programmatic and marketplace ads</b> for brands that need them.</li>'
        '<li><b>Tracking:</b> Google Tag Manager, GA4, Meta events, clean monthly reports.</li>'
        '<li><b>Pre-checks:</b> my free extension <a href="/blog/adcheck-meta-ad-rejection-checker-chrome-extension/">AdCheck</a> flags Meta wording likely to be rejected.</li></ul>'
        '<h2>What I will not promise</h2>'
        '<p>I will not promise a cost per lead before I see the account. Results depend on the offer, the page, the market and the budget. I will promise a plan, a report every month and a straight answer when something fails.</p>'),
    faq=[
        ('What does a performance marketing consultant do?', 'A performance marketing consultant plans and runs paid ads that are tied to a measurable goal, such as leads or sales, checks tracking, and reports cost and results by campaign.'),
        ('What is a media plan?', 'A media plan sets the audiences, channels, budget, timing and the rules for stopping or scaling each campaign before money is spent.'),
        ('What is a good cost per lead on Meta in India?', 'It depends on the industry and lead type. In the account above, form leads cost ₹127 to ₹542 and OTP verified leads cost ₹421 to ₹843. Judge it against the cost of a qualified call, not a form fill.'),
        ('Do you handle the ad spend?', 'The ad budget is yours and is paid to the platform. I plan and run the campaigns and report the spend line by line.'),
        ('Can you run Meta and Google together?', 'Yes. I usually start with the channel closest to buying intent and add the other once tracking is clean.'),
        ('How do we start?', 'Book a free call, share your goal and budget, and I will tell you honestly if I can help.')],
    related=['digital-marketing-consultant-india', 'marketing-automation-services-india', 'seo-consultant-india'],
    blogs=[('Meta lead generation case study', 'meta-lead-generation-case-study-otp-verified-leads'), ('AI in advertising on Meta and Google', 'ai-in-advertising-meta-google-ads'), ('AdCheck build log', 'adcheck-meta-ad-rejection-checker-chrome-extension')],
    service_type='Performance marketing'))

# 4. Agentic AI
SERVICES.append(dict(
    slug='agentic-ai-consultant-india', crumb='Agentic AI consultant in India', tag='AI',
    title='Agentic AI Consultant in India: AI Agents and AI Integration | KNR',
    desc='Agentic AI consultant and architect in India. AI agents, MCP and AI integration into your CRM, ads and reports, with approval steps. Tools I built and how I work.',
    kw='agentic AI consultant India, agentic AI services India, agentic AI architect India, AI integration services India, AI agents for business India, MCP consultant, AI automation consultant India',
    h1='Agentic AI Consultant in India: AI Agents That Work Inside Your Business',
    dek='I design AI agents, connect them to your tools, and set the limits and review steps so a person stays in charge. I also build the software myself.',
    answer='I am an agentic AI consultant and architect in India. I find a repeated job, such as lead follow up, ad audits or reports, build an AI agent that does it, connect it to your CRM, sheets or ad accounts, and add approval steps for anything risky. I have built and shipped my own AI tools, and I teach marketers to connect AI to ad accounts using MCP.',
    card='AI agents and AI integration with limits and approval steps, from someone who ships.',
    body=lambda: (
        '<h2>What I build</h2><ul>'
        '<li><b>AI agents for repeat jobs.</b> Lead follow up, CRM updates, ad account audits, weekly reports, content checks.</li>'
        '<li><b>AI integration.</b> Connect AI to your CRM, Google Sheets, WhatsApp, Meta and Google accounts through n8n, APIs and MCP.</li>'
        '<li><b>Limits and review.</b> What the agent can read, what it can change, and what a person must approve first.</li>'
        '<li><b>Team training.</b> Your team learns to run and check the agent, so it does not depend on me.</li></ul>'
        '<h2>Where agents help, and where a person must approve</h2>'
        + tbl(['Job', 'Agent can do', 'A person approves', 'Main risk'], [
            ['Lead follow up', 'Reply, tag, book the call', 'Offers, prices, refunds', 'Wrong promise to a lead'],
            ['Ad account audit', 'Read data, list issues', 'Any change to budget or ads', 'Bad advice from partial data'],
            ['Reporting', 'Pull numbers, draft the summary', 'What goes to the client', 'Wrong number in a report'],
            ['CRM updates', 'Fill fields, route leads', 'Deleting or merging records', 'Silent data damage']])
        + '<h2>Proof: things I built and run</h2><ul>'
        '<li><b>Dealfox AI CRM.</b> An AI CRM suite that I founded.</li>'
        '<li><b>AdCheck.</b> A Chrome extension that reads your ad inside Meta Ads Manager and marks wording likely to be rejected. <a href="/blog/adcheck-meta-ad-rejection-checker-chrome-extension/">Build log</a>.</li>'
        '<li><b>Shika AI.</b> A desktop buddy that types for you and keeps you on task. <a href="/blog/shika-ai-desktop-buddy-hobby-project/">Build log</a>.</li>'
        '<li><b>AI assisted SEO.</b> Claude drafts, a person checks, and the tools are connected to Search Console and Bing data. The result was <a href="/blog/seo-case-study-rank-1-google-15-days/">rank 1 in 15 days</a> on a new site.</li>'
        '<li><b>Teaching.</b> I have taught students to use Claude for ad work, including building their own skills, connecting Meta through MCP and running live audits.</li></ul>'
        '<h2>How an agentic AI project runs</h2>'
        + steps([('Pick one job.', 'The most repeated, lowest risk job that takes real hours today.'), ('Prototype fast.', 'A working version in 48 hours and a first draft in a week, the same rhythm as my <a href="/services/rapid-product-development-india/">product development</a> work.'), ('Add limits.', 'Permissions, approval steps and a log of what the agent did.'), ('Hand over.', 'Your team learns to run it. We then pick the next job.')])
        + '<p>New to the idea? Read <a href="/blog/what-is-agentic-ai/">what agentic AI is</a>, then <a href="/blog/agentic-ai-for-indian-smes-automation-guide/">the guide for Indian SMEs</a>, with costs and a 30 day plan.</p>'),
    faq=[
        ('What does an agentic AI consultant do?', 'An agentic AI consultant finds a repeated job in your business, builds an AI agent for it, connects it to your tools and sets limits and review steps. Then your team learns to run it.'),
        ('What is an agentic AI architect?', 'An agentic AI architect designs the whole system around the agent: the job, the tools it may use, the data it can see, what it can do alone and how a person reviews it.'),
        ('What is AI integration?', 'It means connecting AI to the tools you already use, such as a CRM, a sheet, WhatsApp or an ad account, so the AI works on your real data with permission.'),
        ('Is it safe to give an AI agent access to my ad account?', 'Start read-only. Let the agent report and suggest, and keep a person approving any change to budget, ads or customer messages.'),
        ('Do I need to be technical?', 'No. I explain each step in plain words and train your team on how to run and check the agent.'),
        ('How do we start?', 'Book a free call. I will ask for one job you repeat every week and tell you honestly if an agent suits it.')],
    related=['marketing-automation-services-india', 'rapid-product-development-india', 'digital-marketing-training-india'],
    blogs=[('What is agentic AI?', 'what-is-agentic-ai'), ('Agentic AI in marketing', 'agentic-ai-in-marketing'), ('What is MCP?', 'what-is-mcp-model-context-protocol'), ('Best agentic AI consultant in India: buyer\'s guide', 'best-agentic-ai-consultant-in-india')],
    service_type='Agentic AI consulting and AI integration'))

# 5. Marketing automation
SERVICES.append(dict(
    slug='marketing-automation-services-india', crumb='Marketing automation services in India', tag='Automation',
    title='Marketing Automation Services in India: n8n, WhatsApp and CRM | KNR',
    desc='Marketing automation in India with n8n, WhatsApp and CRM: lead capture, follow up, routing and reports, with a human check. Real set up from a live ads program.',
    kw='marketing automation services India, marketing automation consultant India, n8n automation India, WhatsApp automation India, lead nurture automation, CRM automation India, AI marketing automation',
    h1='Marketing Automation Services in India: Leads in, Follow Up Out',
    dek='I connect your lead sources, WhatsApp, CRM and reports so repeat work runs by itself, and a person reviews anything that matters.',
    answer='I build marketing automation in India with n8n, WhatsApp tools and CRMs. A lead comes from a Meta form, a website or a landing page, gets cleaned and routed, receives a timely follow up and lands in a call booking, and your team sees it in one place. I run this kind of flow for a live ads program, and I add AI only where it helps.',
    card='Lead capture, WhatsApp follow up, CRM and reports that run on their own.',
    body=lambda: (
        '<h2>What I automate</h2><ul>'
        '<li><b>Lead capture.</b> Meta instant forms, website forms and landing page forms into one place.</li>'
        '<li><b>Lead follow up.</b> WhatsApp and email messages that fire at the right time, with an opt-out that works.</li>'
        '<li><b>Routing and CRM.</b> The right lead to the right person, with fields filled and duplicates checked.</li>'
        '<li><b>Reports.</b> Weekly numbers pulled from ads, forms and CRM into a clean sheet or message.</li>'
        '<li><b>AI steps.</b> Sorting, summarising, drafting replies and flagging issues, always with a person approving the risky parts.</li></ul>'
        '<h2>Proof: a live lead nurture flow</h2>'
        '<p>For Ads Mentor I set up one nurture flow on WhatsApp that handles leads from three sources: Meta instant forms, Meta ads to the website, and website lead forms. Some people also arrive through a WhatsApp button on the landing page. One flow serves all of them. The flow ends at a call booking, because payment is taken on the call. Opt-out is a plain STOP reply shown in the message footer, and the default auto replies were switched off so people do not get two messages.</p>'
        '<p>I also build the tools behind such flows. My free <a href="/blog/n8n-ai-agents-marketing-automation/">n8n workflow guide</a> shows how an AI agent fits into a marketing workflow.</p>'
        '<h2>A simple map of one flow</h2>'
        + tbl(['Step', 'What happens', 'Tool'], [
            ['1. Capture', 'Lead arrives from a form or ad', 'Meta, website, landing page'],
            ['2. Clean', 'Phone and name checked, duplicates removed', 'n8n'],
            ['3. Follow up', 'WhatsApp message with a link to book a call', 'WhatsApp tool'],
            ['4. Route', 'Lead goes to the right person and CRM stage', 'CRM'],
            ['5. Report', 'Weekly count of leads, calls booked and drop offs', 'Sheet or message']])
        + '<h2>How a project runs</h2>'
        + steps([('Map.', 'We draw your current lead path and mark where leads are lost.'), ('Prototype.', 'A working flow in 48 hours on a test list, then a first draft within a week.'), ('Test.', 'We run real leads through it with your team watching.'), ('Hand over.', 'Written steps, a log and a short training for your team.')])
        + '<p>If you want to see how I think about agents, read <a href="/services/agentic-ai-consultant-india/">agentic AI consulting</a>. For ads that feed these flows, see <a href="/services/performance-marketing-consultant-india/">performance marketing</a>.</p>'),
    faq=[
        ('What is marketing automation?', 'It means software does repeat marketing jobs, such as capturing leads, sending follow ups, routing leads and building reports, so your team spends time on conversations.'),
        ('Which tools do you use?', 'n8n for workflows, WhatsApp tools such as Interakt, your CRM, Google Sheets and APIs. I choose by what you already have.'),
        ('Can automation send WhatsApp messages safely?', 'Yes, with approved templates, consent and a clear opt-out. I set up the opt-out and avoid anything that looks like spam.'),
        ('Do you add AI to the automation?', 'Only where it helps, such as sorting or drafting. Anything that talks to a customer about price or promises has a person in the loop.'),
        ('How fast can I see a first version?', 'A prototype in 48 hours and a first draft in a week, once the lead path and tool access are agreed.'),
        ('How do we start?', 'Book a free call and tell me where leads are getting lost today.')],
    related=['agentic-ai-consultant-india', 'performance-marketing-consultant-india', 'rapid-product-development-india'],
    blogs=[('n8n for AI agents in marketing', 'n8n-ai-agents-marketing-automation'), ('Agentic AI for Indian SMEs', 'agentic-ai-for-indian-smes-automation-guide'), ('AI in marketing', 'ai-in-marketing')],
    service_type='Marketing automation'))

# 6. Product development
SERVICES.append(dict(
    slug='rapid-product-development-india', crumb='Rapid product development in India', tag='Build',
    title='Rapid Product Development India: Prototype in 48 Hours | KNR',
    desc='Rapid product and software development in India. Working prototype in 48 hours, first draft in a week, final in 30 days. Chrome extensions, WordPress plugins, web apps, AI tools.',
    kw='rapid prototype development India, MVP development India, prototype in 48 hours, custom software development India, Chrome extension development India, WordPress plugin development India, AI app development India',
    h1='Product Development in India: Prototype in 48 Hours, First Draft in a Week, Final in 30 Days',
    dek='Most developers ask you to wait. I show you a working prototype in 48 hours, a first draft in a week and a finished product in 30 days, on any development project.',
    answer='My delivery model for development projects is simple. A working prototype in 48 hours. A first draft in one week. The finished, tested product in 30 days. I build Chrome extensions, WordPress plugins, web apps, dashboards and AI tools, and I have shipped my own, so you can see the quality before you hire me. I confirm the dates in writing after the first call.',
    card='Prototype in 48 hours, first draft in a week, final in 30 days. Products I already shipped.',
    body=lambda: (
        '<h2>The delivery model</h2>'
        + pf([('48 hours', 'Working prototype you can click'), ('1 week', 'First draft with the main features'), ('30 days', 'Final, tested and handed over')])
        + tbl(['Stage', 'You get', 'You do'], [
            ['Day 0', 'A short call, a written scope and confirmed dates', 'Share the goal, examples and access'],
            ['48 hours', 'A working prototype of the core idea', 'Try it and tell me what is wrong'],
            ['Week 1', 'First draft with the main features and real data', 'Review it with your team'],
            ['Day 30', 'Final version, tests, fixes and written handover', 'Sign off and go live']])
        + '<p>The aim of the first two stages is to find mistakes while they are cheap. You see something real early, so you can change direction in week one and not in month three.</p>'
        '<h2>What I build</h2><ul>'
        '<li>Chrome extensions and browser tools.</li>'
        '<li>WordPress plugins and custom features.</li>'
        '<li>Web apps, dashboards and internal tools.</li>'
        '<li>AI agents and automations, see <a href="/services/agentic-ai-consultant-india/">agentic AI consulting</a>.</li>'
        '<li>Simulators and training tools.</li></ul>'
        '<h2>Proof: products I shipped myself</h2><ul>'
        '<li><b>AdCheck.</b> A Chrome extension that flags Meta ad wording likely to be rejected. <a href="/blog/adcheck-meta-ad-rejection-checker-chrome-extension/">Build log</a>.</li>'
        '<li><b>Big SEO Programmatic.</b> A WordPress plugin that builds SEO pages in bulk, with 100+ active installs. <a href="/blog/programmatic-seo-wordpress-plugin-big-seo-programmatic/">Build log</a>.</li>'
        '<li><b>Backstep Updates.</b> A free WordPress plugin that rolls back bad plugin updates. <a href="/blog/backstep-updates-wordpress-plugin-rollback/">Build log</a>.</li>'
        '<li><b>Shika AI.</b> A desktop buddy with offline voice typing. <a href="/blog/shika-ai-desktop-buddy-hobby-project/">Build log</a>.</li>'
        '<li><b>Dealfox AI CRM.</b> An AI CRM suite that I founded.</li>'
        '<li><b>A login-only web edition of my book</b> with an admin panel and per-user notes, live at <a href="https://books.iamknr.in/" rel="noopener">books.iamknr.in</a>.</li></ul>'
        '<h2>What I need from you</h2><ul>'
        '<li>The goal in one sentence and who will use the product.</li>'
        '<li>Two or three examples you like.</li>'
        '<li>Access to any account or data the product needs.</li>'
        '<li>One person who can answer questions within a day.</li></ul>'
        '<div class="note"><b>Be clear on scope.</b> The 48 hour, one week and 30 day marks start once the scope and access are agreed in writing. If a project is very large, I split it into phases and give each phase the same rhythm.</div>'),
    faq=[
        ('How can you build a prototype in 48 hours?', 'I build with a stack I know well and use AI coding tools for the routine parts, and I keep the first prototype to the single core idea. It is not the full product, it is something you can click and judge.'),
        ('What if the project is big?', 'I split it into phases, and each phase follows the same rhythm of a prototype, a first draft and a final. You see progress every week.'),
        ('What do you build?', 'Chrome extensions, WordPress plugins, web apps, dashboards, AI agents and automations, and internal tools.'),
        ('Who owns the code?', 'Ownership, payment terms and handover are agreed in writing before work starts, and I hand over the source with written notes.'),
        ('How is the price decided?', 'I quote in writing after the scope call and before any work starts, so you know the cost for each phase.'),
        ('How do we start?', 'Book a free call, share the idea, and I will confirm what can be shown in 48 hours.')],
    related=['agentic-ai-consultant-india', 'marketing-automation-services-india', 'digital-marketing-consultant-india'],
    blogs=[('AdCheck build log', 'adcheck-meta-ad-rejection-checker-chrome-extension'), ('Programmatic SEO WordPress plugin', 'programmatic-seo-wordpress-plugin-big-seo-programmatic'), ('Backstep Updates plugin', 'backstep-updates-wordpress-plugin-rollback'), ('Shika AI desktop buddy', 'shika-ai-desktop-buddy-hobby-project')],
    service_type='Software and product development'))

# 7. Training
SERVICES.append(dict(
    slug='digital-marketing-training-india', crumb='Digital marketing training in India', tag='Training',
    title='Digital Marketing Training in India: Corporate and 1:1 Sessions | KNR',
    desc='Digital marketing and AI training in India: corporate team sessions, one on one coaching, plus the Ads Mentor and AI in Marketing live courses. Book a session and get the book.',
    kw='corporate digital marketing training India, digital marketing trainer India, one on one digital marketing coaching, corporate training digital marketing, AI marketing training India, Meta ads training India',
    h1='Digital Marketing Training in India: Corporate Sessions, 1:1 Coaching and Live Courses',
    dek='Pick how you want to learn: a live course with Ads Mentor or AI in Marketing, a session for your team, or one hour with me alone.',
    answer='I train marketers in four ways. Join a live course with Ads Mentor or AI in Marketing (AIM). Book a corporate session for your team on Meta ads, Google ads, AI in marketing or automation. Book a one on one session with me. Or start with my book, The Ad Account Nobody Shows You. I have trained more than 4,000 marketers in live classes.',
    card='Live courses, corporate sessions, one on one coaching and the book, all in one place.',
    body=lambda: (
        '<h2>Choose how you want to learn</h2>'
        '<div class="opts">'
        '<div class="opt"><div class="k">Live course</div><h3>Ads Mentor</h3><p>Live online digital marketing training taught by a team of trainers, with a 1 month agency internship. The next batch starts on 10 December 2026. Check seats and fees on the site.</p><a class="btn" href="https://adsmentor.in" rel="noopener">Go to adsmentor.in</a></div>'
        '<div class="opt"><div class="k">Live course</div><h3>AI in Marketing (AIM)</h3><p>A live online AI digital marketing course with AI in every module, live projects, an agency internship and six months of mentor support. Fees and tools are on the site.</p><a class="btn" href="https://aiinmarketing.in" rel="noopener">Go to aiinmarketing.in</a></div>'
        f'<div class="opt"><div class="k">For companies</div><h3>Corporate session</h3><p>A half day or full day for your team, built around your accounts and tools. Topics below. Book a call to tell me your team size and goal.</p><a class="btn" href="{CALL}" rel="noopener">Book a corporate session</a></div>'
        f'<div class="opt"><div class="k">For you</div><h3>One on one session</h3><p>One hour with me on your ad account, your career move, your agency or your AI set up. Bring your screen and your questions.</p><a class="btn" href="{CALL}" rel="noopener">Book a one on one</a></div>'
        '</div>'
        '<h2>Corporate session topics</h2><ul>'
        '<li>Meta ads from set up to scaling, including lead generation and tracking.</li>'
        '<li>Google Search, YouTube and Demand Gen for marketing teams.</li>'
        '<li>AI in marketing: Claude, ChatGPT and Gemini inside your daily work.</li>'
        '<li>Agentic AI and n8n for marketers: first agents, limits and approvals.</li>'
        '<li>SEO and AI search visibility for content teams.</li>'
        '<li>Reporting and tracking with Google Tag Manager and GA4.</li></ul>'
        '<h2>How a corporate session runs</h2><p>Sessions run online, or offline at your place.</p>'
        + steps([('Call.', 'You share the team, the tools they use and the result you want.'), ('Plan.', 'I send a short agenda and what your team should bring.'), ('Live session.', 'Hands-on work on real accounts or sample accounts, not slides only.'), ('Follow up.', 'Notes, checklists and a short Q and A after the session.')])
        + '<h2>From the classroom</h2><p>Two photos from live classes I teach. Nothing staged, no stock images.</p>'
        '<div class="gal"><figure class="gimg"><img src="/svc/img/class-group.jpg" alt="Kailas Nath R with students after a live digital marketing class" loading="lazy" width="1280" height="960"><figcaption>After a live class</figcaption></figure>'
        '<figure class="gimg"><img src="/svc/img/class-selfie.jpg" alt="Selfie of Kailas Nath R with a batch of digital marketing students" loading="lazy" width="1200" height="900"><figcaption>A batch from a live class</figcaption></figure></div>'
        + '<h2>Why learn from me</h2><ul>'
        '<li>I run paid ads and SEO for brands, so I teach what works this month.</li>'
        '<li>7+ years in digital marketing and 4,000+ marketers trained in live classes.</li>'
        '<li>Real accounts and real numbers. See my <a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">Meta case study</a> and <a href="/blog/seo-case-study-rank-1-google-15-days/">SEO case study</a>.</li>'
        '<li>I build the tools too, so I can teach AI and automation, not only ads.</li></ul>'
        '<h2>Start with the book</h2><p>If you want to learn at your own pace first, read the book below. It has 160+ real screenshots and 75 step by step chapters.</p>@@BOOK@@'),
    faq=[
        ('Do you offer corporate digital marketing training in India?', 'Yes. I run team sessions on Meta ads, Google ads, AI in marketing, agentic AI and SEO, built around your accounts. Book a corporate session to start.'),
        ('Can I book a one on one session?', 'Yes. Book an hour on Topmate and bring your ad account, your questions or your career plan.'),
        ('What is the difference between Ads Mentor and AIM?', 'Ads Mentor is a live digital marketing training with an agency internship. AIM is a live AI digital marketing course with AI in every module. Both are live and online. See each site for fees and dates.'),
        ('Is the training online or in person?', 'The courses are live online. Corporate sessions can be online or offline at your place, depending on the team and location.'),
        ('Where can I get the book?', 'At books.iamknr.in. It is called The Ad Account Nobody Shows You and covers Meta, LinkedIn, TikTok, Snapchat and X.'),
        ('Do you guarantee a job after the course?', 'No training can honestly guarantee that. The programs offer placement support such as interview prep and application help, and the details are on each site.')],
    related=['best-digital-marketing-trainer-mentor-india', 'digital-marketing-consultant-india', 'seo-consultant-india'],
    blogs=[('AI in marketing, explained', 'ai-in-marketing'), ('AI in advertising on Meta and Google', 'ai-in-advertising-meta-google-ads'), ('What is agentic AI?', 'what-is-agentic-ai')],
    service_type='Digital marketing and AI training', book=True))

INDEX_COPY = 'Eight services, one person. Each page shows real proof, the limits of that proof and how a project starts.'


REC = 'https://www.linkedin.com/in/iamknr/details/recommendations/'

# 8. Trainer / mentor page
SERVICES.append(dict(
    slug='best-digital-marketing-trainer-mentor-india', crumb='Digital marketing trainer and mentor in India', tag='Trainer',
    title='Digital Marketing Trainer and Mentor in India | KNR',
    desc='How to choose a digital marketing trainer or mentor in India, and what I offer: live courses, 1:1 mentoring and corporate sessions. 4,000+ marketers trained. Real student words.',
    kw='best digital marketing trainer in India, digital marketing mentor India, digital marketing coach India, AI marketing trainer India, Meta ads trainer India, SEO trainer India, one on one digital marketing mentor',
    h1='Digital Marketing Trainer and Mentor in India: How to Choose the Right One',
    dek='Search for the best digital marketing trainer in India and you get a list of paid rankings. Here is a better way to pick, and an honest look at how I teach.',
    answer='A good digital marketing trainer in India runs real campaigns this year, teaches on live accounts, answers doubts after class and shows student results you can check. I am Kailas (KNR) Nath R. I run paid ads and SEO for brands, have trained more than 4,000 marketers in live classes, and teach through Ads Mentor, AI in Marketing, one on one mentoring and corporate sessions.',
    card='How to pick a trainer, plus live courses, 1:1 mentoring and corporate sessions, with student words.',
    body=lambda: (
        '<h2>Five checks before you pay any trainer</h2>'
        + steps([
            ('Do they run campaigns now?', 'Ask which accounts they manage this month. Tools and rules change every quarter, so a trainer who stopped practising teaches last year\'s method.'),
            ('Can you see their work?', 'Look for published case studies with numbers and limits. Be careful with results shown only as screenshots without context.'),
            ('Is the teaching live and hands-on?', 'You should work on real or sample accounts in class, not only watch slides or recordings.'),
            ('What happens after class?', 'Ask about doubt support, mentoring and the length of it. Learning happens when you apply it.'),
            ('Are the promises honest?', 'Nobody can guarantee a job or a salary. Placement support such as interview prep is fine. A guaranteed package is a warning sign.')])
        + '<h2>How I teach</h2><ul>'
        '<li><b>I practise what I teach.</b> I run paid ads and SEO for brands. My <a href="/blog/meta-lead-generation-case-study-otp-verified-leads/">Meta lead generation case study</a> and <a href="/blog/seo-case-study-rank-1-google-15-days/">SEO case study</a> show real numbers and the limits.</li>'
        '<li><b>I build the tools.</b> I write code, so I can teach AI, automation and agentic AI along with ads and SEO.</li>'
        '<li><b>Hands-on.</b> Sessions use live accounts, audits and live projects.</li>'
        '<li><b>Scale.</b> 7+ years in digital marketing and more than 4,000 marketers trained in live classes.</li></ul>'
        '<h2>What students say</h2>'
        + '@@TESTIMONIALS@@' +
        '<h2>Ways to learn with me</h2>'
        '<div class="opts">'
        '<div class="opt"><div class="k">Live course</div><h3>Ads Mentor</h3><p>Live online digital marketing training with a team of trainers and a 1 month agency internship. Next batch starts 10 December 2026.</p><a class="btn" href="https://adsmentor.in" rel="noopener">Go to adsmentor.in</a></div>'
        '<div class="opt"><div class="k">Live course</div><h3>AI in Marketing</h3><p>Live online AI digital marketing course with AI in every module, live projects and six months of mentor support.</p><a class="btn" href="https://aiinmarketing.in" rel="noopener">Go to aiinmarketing.in</a></div>'
        f'<div class="opt"><div class="k">Mentoring</div><h3>One on one</h3><p>One hour on your account, career or agency. Bring your screen and your questions.</p><a class="btn" href="{CALL}" rel="noopener">Book a one on one</a></div>'
        f'<div class="opt"><div class="k">For companies</div><h3>Corporate session</h3><p>A team session built around your accounts and tools. Tell me the goal on a call.</p><a class="btn" href="{CALL}" rel="noopener">Book a corporate session</a></div>'
        '</div>'
        '<p>See every option on the <a href="/services/digital-marketing-training-india/">digital marketing training page</a>.</p>'),
    faq=[
        ('Who is the best digital marketing trainer in India?', 'No honest list can name one for everyone. Pick by five checks: current campaigns, public proof, live hands-on teaching, support after class and realistic promises. I am one option, and this page shows my proof.'),
        ('What is the difference between a trainer and a mentor?', 'A trainer teaches a fixed course to a group. A mentor works with you on your own account or career over time. I offer both, through live courses and one on one sessions.'),
        ('How do I book a one on one mentoring session?', 'Book an hour on Topmate, share your account or goal in advance, and bring your screen to the call.'),
        ('Do you teach AI marketing?', 'Yes. AI in Marketing (AIM) is a live course where every module uses AI, and my corporate sessions cover Claude, ChatGPT, Gemini, n8n and agentic AI for marketers.'),
        ('Are the testimonials real?', 'They are LinkedIn recommendations written by past students, quoted as written. Each one is on my LinkedIn profile, linked from this page.'),
        ('Do you guarantee placement?', 'No. Training can offer interview prep and application help, but a job depends on you and the market.')],
    related=['digital-marketing-training-india', 'digital-marketing-consultant-india', 'agentic-ai-consultant-india'],
    blogs=[('Best digital marketing consultant in India', 'best-digital-marketing-consultant-in-india'), ('AI in marketing, explained', 'ai-in-marketing'), ('Meta lead generation case study', 'meta-lead-generation-case-study-otp-verified-leads')],
    service_type='Digital marketing training and mentoring', tm=True))

STACK = {
 'seo-consultant-india': ('What you get', 'Four parts of an SEO engagement', [('Query research', 'Real search phrases, the pages that rank today and where a better page can win.'), ('Pages that answer', 'Answer first, price shown, tables, FAQs and a clear next step.'), ('Technical set up', 'Schema, sitemap, robots, internal links, speed, Google and Bing.'), ('AI search visibility', 'Short direct answers, FAQ schema and llms.txt so AI tools can cite you.')]),
 'digital-marketing-consultant-india': ('How it works', 'One consultant for the whole funnel', [('Audit', 'Tracking, ad accounts, site and funnel checked first. You get a ranked list of fixes.'), ('Plan', 'Channels, budget split and targets written down, with the reason for each.'), ('Run', 'Ads, SEO, landing pages and automation run with weekly checks.'), ('Report', 'Plain monthly numbers, including what did not work.')]),
 'performance-marketing-consultant-india': ('How it works', 'Four steps from spend to leads', [('Media plan', 'Budget split by channel and audience, built before any ad goes live.'), ('Tracking', 'Pixels, events and lead quality set up so you pay for real leads.'), ('Creative and testing', 'Offer, hook and format tests with one change at a time.'), ('Scale or stop', 'Cut what costs more, grow what holds its cost per lead.')]),
 'agentic-ai-consultant-india': ('What I build', 'Agents that do one job well', [('Find the job', 'One repeating task with a clear result, such as lead follow up or reporting.'), ('Build the agent', 'Claude, n8n or code, with tools the agent may use and tools it may not.'), ('Add approvals', 'A person approves anything that spends money or messages a customer.'), ('Watch and improve', 'Logs, limits and a weekly review so it stays useful.')]),
 'marketing-automation-services-india': ('What gets automated', 'From lead to follow up', [('Capture', 'Forms, ads and WhatsApp feed one clean lead list.'), ('Nurture', 'Email and WhatsApp sequences that reply to what the lead did.'), ('Hand off', 'Sales gets the right lead at the right time, with context.'), ('Measure', 'Dashboards show each step so you can fix the weak one.')]),
 'rapid-product-development-india': ('The deal', 'A prototype in 48 hours', [('48 hours', 'A working prototype of your idea you can click through.'), ('1 week', 'A first full draft you can test with real users.'), ('30 days', 'Finalised and ready to go live. Dates are confirmed in writing after the first call.'), ('After launch', 'Fixes and changes agreed in writing.')]),
 'digital-marketing-training-india': ('Pick your path', 'Four ways to learn', [('Live course', 'Ads Mentor or AI in Marketing, live and online, with projects and an internship.'), ('Corporate session', 'A team session built around your accounts and tools.'), ('One on one', 'One hour on your account, career or agency.'), ('The book', 'The Ad Account Nobody Shows You, 160+ screenshots and 75 SOPs.')]),
 'best-digital-marketing-trainer-mentor-india': ('Why it works', 'How I teach', [('Live accounts', 'Real or sample accounts in class, not slides only.'), ('Current methods', 'I run ads and SEO now, so you learn what works this month.'), ('Doubt support', 'Questions are answered after class, and mentoring continues.'), ('Honest promises', 'Placement support, never a guaranteed job.')]),
}
CHIPS = {
 'seo-consultant-india': [('#1', 'Google India in 15 days'), ('DA 0', 'site at launch'), ('₹3.2 Cr+', 'ad budget managed in 5 years')],
 'digital-marketing-consultant-india': [('₹3.2 Cr+', 'ad budget managed in 5 years'), ('7+', 'years'), ('143', 'leads in one case study')],
 'performance-marketing-consultant-india': [('₹3.2 Cr+', 'ad budget managed in 5 years'), ('₹732 to ₹511', 'cost per lead in one case study')],
 'agentic-ai-consultant-india': [('4', 'own AI tools built'), ('7+', 'years'), ('₹3.2 Cr+', 'ad budget managed in 5 years')],
 'marketing-automation-services-india': [('4,000+', 'marketers trained'), ('7+', 'years'), ('₹3.2 Cr+', 'ad budget managed in 5 years')],
 'rapid-product-development-india': [('48 hrs', 'first prototype'), ('30 days', 'to final')],
 'digital-marketing-training-india': [('4,000+', 'marketers trained'), ('₹3.2 Cr+', 'ad budget managed in 5 years'), ('10 Dec', 'next Ads Mentor batch')],
 'best-digital-marketing-trainer-mentor-india': [('4,000+', 'marketers trained'), ('₹3.2 Cr+', 'ad budget managed in 5 years'), ('6', 'LinkedIn recommendations')],
}

def testimonials():
    d = json.load(open('_src/testimonials.json', encoding='utf8'))
    figs = ''.join(f'<figure class="rv"><blockquote>&ldquo;{html.escape(t["q"])}&rdquo;</blockquote><figcaption><b>{html.escape(t["name"])}</b>Learned: {html.escape(t["what"])}<br>LinkedIn recommendation</figcaption></figure>' for t in d)
    return f'<div class="tm">{figs}</div><p class="tmnote">Quoted from LinkedIn recommendations written by past students, shortened only. <a href="{REC}" rel="noopener">Read all recommendations on LinkedIn</a>.</p>'

SHELL_CSS = '<link rel="stylesheet" href="/blog/blog.css?v=7">'
def shell(h, region='india'):
    h = h.replace('</head><body>', f'</head><body data-region="{region}" class="sv">', 1)
    h = h.replace(SHELL_CSS, SHELL_CSS + '<link rel="stylesheet" href="/svc/svc.css?v=7">', 1)
    return h.replace('</body>', '<script src="/svc/svc.js?v=2" defer></script></body>', 1)

def hero(eyebrow, h1, dek, chips):
    a, _, b = h1.partition(': ')
    h = f'{html.escape(a)}: <em>{html.escape(b)}</em>' if b else html.escape(h1)
    ch = ''.join(f'<div><b>{html.escape(n)}</b>{html.escape(l)}</div>' for n, l in chips)
    eb = ''.join(f'<i>{html.escape(x)}</i>' for x in eyebrow)
    return (f'<section class="hero"><div><div class="eb">{eb}</div><h1>{h}</h1><p class="dek">{html.escape(dek)}</p>'
            f'<div class="btns"><a class="bt p" href="{CALL}" rel="noopener">Book a free call <span class="ar">&rarr;</span></a><a class="bt" href="#proof">See the proof <span class="ar">&darr;</span></a></div>'
            f'<div class="chips">{ch}</div></div>'
            '<div class="pic"><picture><source srcset="/svc/knr-portrait.webp" type="image/webp"><img src="/svc/knr-portrait.png" width="400" height="400" alt="Kailas (KNR) Nath R working on his laptop" fetchpriority="high"></picture></div></section>')

def deck(lab, head, cards):
    c = ''.join(f'<div class="card" style="--i:{i}"><div class="n">0{i+1}</div><h3>{html.escape(t)}</h3><p>{html.escape(p)}</p></div>' for i, (t, p) in enumerate(cards))
    return f'<section class="stk"><div class="lab">{html.escape(lab)}</div><h2>{html.escape(head)}</h2><div class="deck">{c}</div></section>'

def closing():
    return (f'<section class="close rv"><h2>Want this for your business?</h2><p>Tell me the goal and I will tell you honestly if I can help. The first call is free.</p>'
            f'<div class="btns"><a class="bt p" href="{CALL}" rel="noopener">Book a free call <span class="ar">&rarr;</span></a><a class="bt" href="{LI}" rel="noopener">Message on LinkedIn <span class="ar">&rarr;</span></a></div></section>')


CITYLINKS = [('mumbai','Mumbai'),('delhi-ncr','Delhi NCR'),('bengaluru','Bengaluru'),('hyderabad','Hyderabad'),('chennai','Chennai'),('pune','Pune'),('kolkata','Kolkata'),('ahmedabad','Ahmedabad')]
def citychips():
    return '<h2>Cities I work with</h2><p>All work is done remotely from India. On-site sessions can be agreed.</p><div class="chipl">' + ''.join(f'<a href="/digital-marketing-consultant-{a}/">{b}</a>' for a, b in CITYLINKS) + '</div><h2>Countries I work with</h2><p>Remote from India, with calls scheduled to your time zone.</p><div class="chipl">' + ''.join(f'<a href="/digital-marketing-consultant-{a}/">{b}</a>' for a, b in [('uae','UAE'),('saudi-arabia','Saudi Arabia'),('oman','Oman'),('qatar','Qatar'),('uk','UK'),('usa','USA')]) + '</div>'

def build(page, BASE, PERSON, BOOK, AUTHOR, AIMALL, DATE='2026-12-01'):
    by = {s['slug']: s for s in SERVICES}
    urls = []
    for s in SERVICES:
        path = f'/services/{s["slug"]}/'
        body = s['body']()
        aimlist = '<ul class="aimlist">' + ''.join(f'<li><a href="https://aiinmarketing.in/blogs/{u}" rel="noopener">{html.escape(t)}<span>{k} &rarr;</span></a></li>' for t, u, k in AIMALL) + '</ul>'
        body = body.replace('@@AIMLIST@@', aimlist).replace('@@BOOK@@', BOOK).replace('@@TESTIMONIALS@@', testimonials())
        if s['slug'] == 'digital-marketing-training-india':
            body = body.replace('<h2>Why learn from me</h2>', '<h2>What students say</h2>' + testimonials() + '<h2>Why learn from me</h2>')
        if s['slug'] in ('performance-marketing-consultant-india','digital-marketing-consultant-india'):
            body = '<div class="note"><b>The wider record.</b> Across five years I have managed more than ₹3.2 crore in ad budget. The case below is one account, shown in full with its limits.</div>' + body
            body += '<div class="note"><b>More proof is coming.</b> Work for other brands is still in progress. Check back in a week or two for new results.</div>'
        if s['slug'] == 'digital-marketing-consultant-india':
            body += citychips()
        faq_html = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in s['faq'])
        rel = ''.join(f'<a href="/services/{r}/"><span>{by[r]["tag"]}</span>{html.escape(by[r]["h1"].split(":")[0])}</a>' for r in s['related'])
        blogs = ''.join(f'<a href="/blog/{u}/"><span>Read</span>{html.escape(t)}</a>' for t, u in s['blogs'])
        lab, head, cards = STACK[s['slug']]
        main = f'''<main><div class="w"><div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / {html.escape(s['crumb'])}</div>
{hero([s['tag'], 'India', 'Works remotely'], s['h1'], s['dek'], CHIPS[s['slug']])}
<div class="answer rv"><b>Short answer</b><p>{s['answer']}</p></div>
{deck(lab, head, cards)}
<article class="sec prose" id="proof">
<div class="by"><span>By <strong><a href="/#about" style="color:inherit">Kailas (KNR) Nath R</a></strong></span><span>Updated <time datetime="{DATE}">1 Dec 2026</time></span></div>
{body}
<h2>Frequently asked questions</h2>
{faq_html}
<h2>Related services</h2><div class="rel">{rel}</div>
<h2>Read the proof</h2><div class="rel">{blogs}</div>
</article>
{closing()}
{AUTHOR}</div></main>'''
        graph = [
            {"@type": "Service", "@id": BASE + path + "#service", "name": s['h1'], "serviceType": s['service_type'], "description": s['desc'], "url": BASE + path, "areaServed": {"@type": "Country", "name": "India"}, "provider": {"@id": BASE + "/#kailas"}, "availableChannel": {"@type": "ServiceChannel", "serviceUrl": CALL}},
            {"@type": "WebPage", "@id": BASE + path + "#webpage", "url": BASE + path, "name": s['title'], "description": s['desc'], "inLanguage": "en-IN", "dateModified": DATE, "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + path + "#service"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer", "h1"]}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services/"}, {"@type": "ListItem", "position": 3, "name": s['crumb']}]},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s['faq']]},
            PERSON]
        os.makedirs(f'services/{s["slug"]}', exist_ok=True)
        open(f'services/{s["slug"]}/index.html', 'w', encoding='utf8').write(shell(page(s['title'], s['desc'], path, main, {"@context": "https://schema.org", "@graph": graph}, s['kw'], ptype='website')))
        urls.append(path)
    cards = ''.join(f'<a class="hc rv" href="/services/{s["slug"]}/"><div class="k">{s["tag"]}</div><h2>{html.escape(s["h1"].split(":")[0])}</h2><p>{html.escape(s["card"])}</p><span class="go">See proof &rarr;</span></a>' for s in SERVICES)
    hub = f'''<main><div class="w"><div class="crumbs"><a href="/">Home</a> / Services</div>
{hero(['Services', 'India'], 'Digital Marketing and Agentic AI Services: Real Proof, One Person', INDEX_COPY, [('₹3.2 Cr+', 'ad budget managed in 5 years'), ('4,000+', 'marketers trained')])}
<div class="answer rv"><b>Short answer</b><p>I am Kailas (KNR) Nath R, a digital marketing and agentic AI consultant in India. I offer SEO, digital marketing consulting, performance marketing, agentic AI and AI integration, marketing automation, rapid product development, training and mentoring. Every service page shows real proof.</p></div>
<div class="hubg">{cards}</div><div class="prose sec">{citychips()}</div>{closing()}{AUTHOR}</div></main>'''
    g = [{"@type": "CollectionPage", "@id": BASE + "/services/#page", "name": "Digital marketing and agentic AI services in India", "url": BASE + "/services/", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#kailas"}, "hasPart": [{"@type": "Service", "name": s['h1'], "url": BASE + f"/services/{s['slug']}/"} for s in SERVICES]},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services"}]}, PERSON]
    os.makedirs('services', exist_ok=True)
    open('services/index.html', 'w', encoding='utf8').write(shell(page('Digital Marketing and Agentic AI Services in India | Kailas Nath R', 'SEO, digital marketing consulting, performance marketing, agentic AI, marketing automation, rapid product development and training in India. Real proof on every page.', '/services/', hub, {"@context": "https://schema.org", "@graph": g}, 'digital marketing services India, agentic AI services India, SEO consultant India, performance marketing India, marketing automation India', ptype='website')))
    return ['/services/'] + urls
