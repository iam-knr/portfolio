import re,json,glob,os,html,sys
sys.path.insert(0,'_src')
from ig import IGS,FIGS
import hero
BASE="https://iamknr.in"
DATE="2026-11-19"
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">'
PERSON={"@type":"Person","@id":BASE+"/#kailas","name":"Kailas (KNR) Nath R","alternateName":"KNR","url":BASE+"/","image":BASE+"/blog/knr.png","jobTitle":"Agentic AI Consultant and Digital Marketing Consultant","sameAs":["https://linkedin.com/in/iamknr/","https://github.com/iam-knr/","https://profiles.wordpress.org/kailasnathr/","https://aiinmarketing.in/author/kailasnathr","https://adsmentor.in"]}
import datetime
def pubdisp(d):
    x=datetime.date.fromisoformat(d);return f'{x.day} {x.strftime("%b %Y")}'
def slugify(t):
    t=re.sub(r'<[^>]+>','',t);t=html.unescape(t).lower();return re.sub(r'[^a-z0-9]+','-',t).strip('-')[:60]
def parse(path):
    raw=open(path,encoding='utf8').read()
    head,body=raw.split('\n---\n',1)
    m={}
    for line in head.strip().strip('-').strip().split('\n'):
        k,v=line.split(':',1);m[k.strip()]=v.strip()
    m['body']=body.strip();return m
arts=[parse(p) for p in sorted(glob.glob('_src/*.html'))]
arts.sort(key=lambda a:int(a['order']))
HEADER=f'''<header class="top"><div class="wide"><a class="logo" href="/">K<b>N</b>R</a><nav aria-label="Main"><a href="/">Home</a><a href="/services/">Services</a><a href="/blog/">Articles</a><a href="/#hire">Hire</a><a href="https://linkedin.com/in/iamknr/" rel="noopener">LinkedIn</a></nav></div></header>'''
AUTHOR='''<section class="author" aria-label="About the author"><img src="/blog/knr.png" width="150" height="150" alt="Kailas (KNR) Nath R working on his laptop" loading="lazy"><div><div class="lab">About the author</div><h2>Kailas (KNR) Nath R</h2><p class="role">Agentic AI Consultant and Digital Marketing Consultant, India</p><p>Kailas runs paid ads for enterprise and retail brands, has managed more than ₹3.2 crore in ad budget over five years, builds AI agents and writes the code himself. He is co-founder of Ads Mentor, founder of Dealfox AI CRM, and has trained more than 4,000 marketers in live classes. He is the author of a book on social media ads. He writes here about what he actually builds and runs, and says plainly when something did not work.</p><ul class="facts"><li>7+ years in digital marketing</li><li>4,000+ marketers trained</li><li>Ads Mentor co-founder</li><li>Dealfox AI CRM founder</li><li>Based in India</li></ul><div class="links"><a href="https://linkedin.com/in/iamknr/" rel="me noopener">LinkedIn</a><a href="https://github.com/iam-knr/" rel="me noopener">GitHub</a><a href="https://aiinmarketing.in/author/kailasnathr" rel="me noopener">AI in Marketing</a><a href="https://adsmentor.in" rel="noopener">Ads Mentor</a><a href="https://books.iamknr.in/" rel="noopener">The book</a><a href="/#hire">Work with Kailas</a></div></div></section>'''
FOOT='''<footer><div class="wide"><div class="row"><a href="/">Home</a><a href="/services/">Services</a><a href="/blog/">All articles</a><a href="/sitemap.xml">Sitemap</a><a href="/llms.txt">llms.txt</a><a href="https://github.com/iam-knr/">GitHub</a></div>&copy; 2026 Kailas (KNR) Nath R. Based in India.</div></footer>'''
def page(title,desc,path,body,schema,kw="",ptype="article",img=None):
    img=img or BASE+'/blog/knr.png'
    url=BASE+path
    return f'''<!DOCTYPE html>
<html lang="en"><head><!-- Google Tag Manager --><script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-THB53BBN');</script><!-- End Google Tag Manager --><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="Kailas (KNR) Nath R">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#ebe7df">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Kailas (KNR) Nath R">
<meta property="og:type" content="{ptype}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{img}">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="/blog/blog.css?v=7">
</head><body><!-- Google Tag Manager (noscript) --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-THB53BBN" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><!-- End Google Tag Manager (noscript) -->
{HEADER}
{body}
{FOOT}
</body></html>'''

BOOK='''<section class="book" aria-label="The book"><img src="https://aiinmarketing.in/wp-content/uploads/2026/11/the-ad-account-nobody-shows-you-book-banner.png" width="1200" height="630" alt="Cover of the book The Ad Account Nobody Shows You, Social Ads Zero to Pro, with 160+ screenshots and 75 step by step SOPs" loading="lazy"><div class="tx"><div class="lab">The book by Kailas</div><h2>The Ad Account Nobody Shows You</h2><p>Social Ads Zero to Pro, 2026 edition. A hands-on guide to paid social on Meta, LinkedIn, TikTok, Snapchat and X, with 160+ real screenshots, 75 step by step chapters and the rules Indian agencies follow.</p><div class="btns"><a class="p" href="https://books.iamknr.in/" rel="noopener">Get the book</a><a href="https://aiinmarketing.in/blogs/the-ad-account-nobody-shows-you-book" rel="noopener">Read about it</a></div></div></section>'''
AIMALL=[("The 2.4 lakh mistake: who really owns your ad account?","who-owns-your-ad-account-case-study","Case study"),("Agentic AI: what to hand to AI agents","agentic-ai-marketing-work-competitors-hand-to-agents","Agentic AI"),("Six AI advertising mistakes that cost clients","ai-advertising-problems-nobody-posts-about","Ads"),("What is vibe marketing? A beginner guide","what-is-vibe-marketing","Definition"),("Zero-click AI search: stay visible and get leads","zero-click-ai-search-and-ads","SEO"),("Automated ad accounts: how marketers stay valuable","ad-accounts-run-themselves","Ads"),("Seven questions to ask before paying for an AI marketing course","ai-in-marketing-course-what-to-look-for","Training"),("Best digital marketing course in India, compared on fees and AI","best-digital-marketing-courses-india-2026-how-to-choose","Training")]
def aim(idx):
    pick=[AIMALL[(idx+k)%8] for k in (0,1,2,3)]
    li=''.join(f'<li><a href="https://aiinmarketing.in/blogs/{u}" rel="noopener">{html.escape(t)}<span>{k} &rarr;</span></a></li>' for t,u,k in pick)
    return f'<section class="aim" aria-label="Articles on AI in Marketing"><h2>More on AI in Marketing</h2><p class="sub">Articles from AIM, the live AI marketing program I teach.</p><ul>{li}</ul><a class="all" href="https://aiinmarketing.in/blogs" rel="noopener">View all articles on aiinmarketing.in &rarr;</a></section>'
AIMCARD='<section class="aimcard" aria-label="AI in Marketing"><div class="lab">AI in Marketing by Ads Mentor</div><h2>Want more? Read the AIM articles</h2><p>Case studies, course guides and ad account lessons from the live AI marketing program I teach, all on aiinmarketing.in.</p><a class="btn" href="https://aiinmarketing.in/blogs" rel="noopener">Go to aiinmarketing.in &rarr;</a></section>'
def faqs(body):
    out=[]
    for m in re.finditer(r'<details><summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>',body,re.S):
        out.append({"@type":"Question","name":html.unescape(re.sub(r'<[^>]+>','',m.group(1))),"acceptedAnswer":{"@type":"Answer","text":html.unescape(re.sub(r'<[^>]+>','',m.group(2)))}})
    return out
for a in arts:
    body=a['body']
    if os.path.exists(f'_src/ext/{a["slug"]}.html'):
        body=body.replace('<h2>Frequently asked questions</h2>',open(f'_src/ext/{a["slug"]}.html',encoding='utf8').read()+'\n<h2>Frequently asked questions</h2>')
    heads=[]
    def addid(m):
        t=m.group(1);i=slugify(t);heads.append((i,re.sub(r'<[^>]+>','',t)));return f'<h2 id="{i}">{t}</h2>'
    body=re.sub(r'<h2>(.*?)</h2>',addid,body)
    body=re.sub(r'<!--FIG:([\w-]+)-->',lambda m:'<figure class="ig">'+FIGS[m.group(1)][1]+'<figcaption>'+html.escape(FIGS[m.group(1)][0])+'</figcaption></figure>',body)
    if a['slug'] in IGS:
        cap,svg=IGS[a['slug']]
        fig=f'<figure class="ig">{svg}<figcaption>{html.escape(cap)}</figcaption></figure>'
        parts=body.split('<h2 id=',2)
        body=parts[0]+'<h2 id='+parts[1]+fig+'<h2 id='+parts[2] if len(parts)==3 else body
    toc='<nav class="toc" aria-label="Table of contents"><b>In this article</b><ol>'+''.join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i,t in heads)+'</ol></nav>'
    words=len(re.sub(r'<[^>]+>',' ',body).split())
    mins=max(1,round(words/220))
    a['words']=words
    rel=[x for x in arts if x['slug']!=a['slug']]
    _bl=[x for x in rel if x['type']=='Build log'];_ot=[x for x in rel if x['type']!='Build log'];rel=_bl[:3]+_ot[:3]
    relh='<h2 style="margin-top:40px">Keep reading</h2><div class="rel">'+''.join(f'<a href="/blog/{x["slug"]}/"><span>{x["type"]}</span>{html.escape(x["h1"])}</a>' for x in rel[:6])+'</div>'
    cta='<div class="cta"><h2>Want this built for your business?</h2><p>I work with brands in India that want agents, automation and ads that are tied to revenue. Tell me the goal and I will tell you honestly if I can help.</p><a class="btn" href="https://linkedin.com/in/iamknr/" rel="noopener">Message Kailas on LinkedIn</a> <a class="btn alt" href="https://topmate.io/iamknr" rel="noopener">Book a free call</a></div>'
    MAGNET='<div class="magnet" id="free-checklist"><div class="lab">Free download</div><h2>Agentic AI Readiness Checklist (PDF)</h2><p>Twenty yes or no questions that show whether your business is ready for an AI agent: goals, data, tools, limits and people. Score yourself in 10 minutes and see which step to take first. No form, no email needed.</p><a class="btn" href="/downloads/agentic-ai-readiness-checklist.pdf" rel="noopener" download>Download the checklist</a></div>'
    has_magnet='class="magnet"' in body
    mm=re.search(r'class="magnet" id="([\w-]+)"><div class="lab">[^<]*</div><h2[^>]*>(.*?)</h2>',body)
    dl=(f'<p class="dl" style="font-size:15px;margin:-6px 0 18px">Free download: <a href="#{mm.group(1)}">{mm.group(2)}</a>, no form needed.</p>' if mm else '') if has_magnet else '<p class="dl" style="font-size:15px;margin:-6px 0 18px">Free download: <a href="#free-checklist">Agentic AI Readiness Checklist (PDF)</a>, no form needed.</p>'
    mag='' if has_magnet else MAGNET
    main=f'''<main><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/blog/">Articles</a> / {html.escape(a['crumb'])}</div>
<article><h1>{a['h1']}</h1><p class="dek">{a['dek']}</p>
<div class="by"><img src="/blog/knr.png" width="44" height="44" alt="" loading="lazy"><span>By <strong><a href="/#about" style="color:inherit">Kailas (KNR) Nath R</a></strong></span><span>Published <time datetime="{a.get('date',DATE)}">{pubdisp(a.get('date',DATE))}</time></span><span>{mins} min read</span></div>
<figure class="hero"><img src="/blog/{a['slug']}/banner.svg" width="1200" height="630" style="display:block;width:100%;max-width:100%;height:auto" alt="{html.escape(hero.CFG[a['slug']][5])}"></figure>
<div class="answer"><b>Short answer</b><p>{a['answer']}</p></div>
{dl}
{toc}
{body}
{cta}
{mag}
{BOOK}
</article>
{AUTHOR}
{relh}</div></main>'''
    fq=faqs(body)
    graph=[{"@type":"Article","@id":BASE+f"/blog/{a['slug']}/#article","headline":a['h1'],"description":a['desc'],"datePublished":a.get("date",DATE),"dateModified":"2026-12-01","inLanguage":"en-IN","wordCount":a["words"],"keywords":a["kw"],"articleSection":a["type"],"isPartOf":{"@id":BASE+"/#website"},"speakable":{"@type":"SpeakableSpecification","cssSelector":[".answer","h1"]},"about":{"@id":BASE+"/#kailas"},"author":{"@id":BASE+"/#kailas"},"publisher":{"@id":BASE+"/#kailas"},"mainEntityOfPage":BASE+f"/blog/{a['slug']}/","image":BASE+f"/blog/{a['slug']}/banner.png","inLanguage":"en-IN","keywords":a['kw'],"wordCount":words},
           {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Articles","item":BASE+"/blog/"},{"@type":"ListItem","position":3,"name":a['crumb']}]},PERSON]
    if fq:graph.append({"@type":"FAQPage","mainEntity":fq})
    os.makedirs(f'blog/{a["slug"]}',exist_ok=True)
    open(f'blog/{a["slug"]}/index.html','w',encoding='utf8').write(page(a['title'],a['desc'],f'/blog/{a["slug"]}/',main,{"@context":"https://schema.org","@graph":graph},a['kw'],img=BASE+f'/blog/{a["slug"]}/banner.png'))
# index
cards=''.join(f'<div class="card"><div class="k">{a["type"]}</div><h2><a href="/blog/{a["slug"]}/">{html.escape(a["h1"])}</a></h2><p>{a["desc"]}</p><div class="m">{max(1,round(a["words"]/220))} min read &middot; {a["words"]:,} words</div></div>' for a in arts)
idx=f'''<main><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Articles</div><h1>Agentic AI, MCP and AI marketing, explained plainly</h1><p class="dek">Long guides from a working practitioner in India. Each one starts with a definition, shows how the thing works in real campaigns, and lists where it fails. The build logs cover the tools I made myself: a desktop buddy, a Chrome extension and two WordPress plugins.</p>
<div class="cards">{cards}</div>
{BOOK}
{AIMCARD}
{AUTHOR}</div></main>'''
g=[{"@type":"CollectionPage","name":"Articles on agentic AI, MCP and AI in marketing","url":BASE+"/blog/","author":{"@id":BASE+"/#kailas"},"hasPart":[{"@type":"Article","headline":a['h1'],"url":BASE+f"/blog/{a['slug']}/"} for a in arts]},PERSON]
open('blog/index.html','w',encoding='utf8').write(page("Articles on Agentic AI, MCP and AI in Marketing | Kailas (KNR) Nath R","Definition-led guides on agentic AI, Model Context Protocol, AI in marketing, AI in advertising and AI landing pages, by Kailas (KNR) Nath R, an agentic AI consultant in India.","/blog/",idx,{"@context":"https://schema.org","@graph":g},ptype="website"))
# services
import services
SVC=services.build(page,BASE,PERSON,BOOK,AUTHOR,AIMALL)
import cities
CITYU=cities.build(page,BASE,PERSON,AUTHOR)+cities.build_countries(page,BASE,PERSON,AUTHOR)
# sitemap, robots, llms
TODAY="2026-12-01"
urls=[("/",1.0,TODAY,BASE+"/blog/knr.png"),("/blog/",0.9,TODAY,None)]+[(u,0.95 if u!="/services/" else 0.9,TODAY,None) for u in SVC]+[(u,0.8,TODAY,None) for u in CITYU]+[(f"/blog/{a['slug']}/",0.9 if a['type'] in ('Case study','Buyer\'s guide') else 0.8,TODAY,BASE+f"/blog/{a['slug']}/banner.png") for a in arts]
def sm(u,p,d,img):
    im=f'<image:image><image:loc>{img}</image:loc></image:image>' if img else ''
    return f'  <url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod><changefreq>weekly</changefreq><priority>{p}</priority>{im}</url>\n'
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+''.join(sm(*u) for u in urls)+'</urlset>\n')
BOTS=["Googlebot","Bingbot","GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Perplexity-User","Google-Extended","Applebot","Applebot-Extended","DuckDuckBot","Amazonbot","cohere-ai","MistralAI-User","YouBot"]
open('robots.txt','w').write("# iamknr.in: everything public is open to search engines and AI search crawlers.\n\n"+''.join(f'User-agent: {b}\nAllow: /\nDisallow: /_src/\n\n' for b in BOTS)+f"User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: {BASE}/sitemap.xml\n# LLM summary: {BASE}/llms.txt\n")
def grp(t):return ''.join(f"- [{a['h1']}]({BASE}/blog/{a['slug']}/): {a['desc']}\n" for a in arts if a['type']==t)
llms=f'''# Kailas (KNR) Nath R

> Kailas (KNR) Nath R is a digital marketing and agentic AI consultant in India, also working as an agentic AI architect and advertising trainer. 7+ years of experience and more than ₹3.2 crore in ad budget managed over five years. He plans and runs Meta and Google ads, designs AI agents and automations with human approval steps, and trains marketers. Co-founder of Ads Mentor, founder of Dealfox AI CRM, author of the book The Ad Account Nobody Shows You, and Digital Marketing and Agentic AI Consultant at Big Stone Agency. Based in India.

Home page: {BASE}/
Contact: https://linkedin.com/in/iamknr/

## What he does
- Digital marketing consulting in India: paid ads on Meta and Google, funnels, tracking, reporting.
- Agentic AI consulting and architecture: AI agents, n8n workflows, MCP connections, with limits and review steps.
- Advertising training through Ads Mentor and AI in Marketing (AIM).

## Services (each page shows real proof)
{''.join(f"- [{s['h1']}]({BASE}/services/{s['slug']}/): {s['desc']}\n" for s in services.SERVICES)}- [All services]({BASE}/services/)

## Cities served remotely from India
{''.join(f"- [Digital marketing consultant in {c['name']}]({BASE}/digital-marketing-consultant-{c['slug']}/)\n" for c in cities.CITIES)}
## Countries served remotely from India
{''.join(f"- [AI and digital marketing consultant for {c['name']}]({BASE}/digital-marketing-consultant-{c['slug']}/)\n" for c in cities.COUNTRIES)}

## Case studies (client names removed)
{grp('Case study')}
## Buyer guides
{grp("Buyer's guide")}
## Guides
{''.join(f"- [{a['h1']}]({BASE}/blog/{a['slug']}/): {a['desc']}\n" for a in arts if a['type'] not in ('Case study',"Buyer's guide",'Build log'))}
## Things he built
{grp('Build log')}- [AdCheck, Meta ad rejection checker (Chrome extension)](https://adcheck.iamknr.in/)
- [Big SEO Programmatic, WordPress plugin](https://wordpress.org/plugins/knr-pseo-generator/)
- [Shika AI, the desktop buddy](https://iam-knr.github.io/desktop-buddy/)

## Profiles and related sites
- [LinkedIn](https://linkedin.com/in/iamknr/)
- [GitHub](https://github.com/iam-knr/)
- [WordPress.org profile](https://profiles.wordpress.org/kailasnathr/)
- [Ads Mentor](https://adsmentor.in)
- [AI in Marketing (AIM)](https://aiinmarketing.in)
- [AIM author page](https://aiinmarketing.in/author/kailasnathr)
- [The book: The Ad Account Nobody Shows You](https://books.iamknr.in/)
'''
open('llms.txt','w').write(llms)
print(len(arts),'articles')
