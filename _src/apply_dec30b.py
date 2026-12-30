import re,sys,glob,html,json;sys.path.insert(0,'_src')
from leads2 import *
D='2026-12-30'
def rd(f):return open(f,encoding='utf8').read()
def wr(f,s):open(f,'w',encoding='utf8').write(s)
def ed(f,L):
    s=rd(f)
    for a,b in L:
        assert a in s,(f,a[:90]);s=s.replace(a,b)
    wr(f,s)
for p in Q:make(p)
def date(f):
    s=rd(f);s=re.sub(r'"dateModified": "[^"]+"',f'"dateModified": "{D}"',s);s=re.sub(r'<time datetime="2026-12-\d\d">\d+ Dec 2026</time>',f'<time datetime="{D}">30 Dec 2026</time>',s);wr(f,s)
def offers(f,x):
    s=rd(f);m=re.search(r'(?s)(<script type="application/ld\+json">)(.*?)(</script>)',s);j=json.loads(m[2])
    for n in j['@graph']:
        if n['@type']=='Service':n['offers']=[{"@type":"Offer","name":a,"price":str(c),"priceCurrency":"INR","url":"https://topmate.io/iamknr"} for a,_,c,_ in x]
    wr(f,s[:m.start(2)]+json.dumps(j,ensure_ascii=False)+s[m.end(2):])
CS='services/digital-marketing-consultant-india/index.html';TP='services/best-digital-marketing-trainer-mentor-india/index.html';TI='services/digital-marketing-training-india/index.html';BL='digital-marketing-consultant-bengaluru/index.html'
more='<p>Read more: <a href="/services/digital-marketing-consultant-small-business-india/">digital marketing consultant for small business</a>, <a href="/services/digital-marketing-consultant-fees-india/">consultant fees in India</a>, <a href="/digital-marketing-consultant-kerala/">Kerala and Kochi</a>, <a href="/digital-marketing-consultant-bengaluru/">Bangalore</a>.</p>'
s=rd(CS);i=s.index('<h2>How we would start</h2>')
s=s[:i]+'<h2>Who I am the right consultant for</h2>'+tb(['You are','I can help with','Probably not me'],[['A small business spending on Meta or Google','Audit, setup, lead quality, landing page','If you need daily posts and reels'],['A brand with an in house team','Strategy, review, training, AI and automation','If you need ten people full time'],['An agency','Second opinion, difficult accounts, team training','If you want the work hidden from the client']])+'<h2>Fees</h2>'+fee(C)+more+s[i:]
s=s.replace('Digital Marketing Consultant in India: All My Proof in One Page | KNR','Digital Marketing Consultant in India: Fees and Proof | KNR').replace('It depends on scope, not on a fixed rate. Ask for a written scope, a report format and a short paid trial. I give a scope after a free call.','My 45 minute consultation is ₹1,999 and a 30 minute ad account review is ₹1,799. Projects and monthly work get a fixed written price after a free call.')
wr(CS,s);offers(CS,C);date(CS)
s=rd(TP);i=s.index('<h2>Ways to learn with me</h2>');s=s[:i]+'<h2>Fees for one to one training</h2>'+fee(TR)+'<p>For a team, see <a href="/services/corporate-digital-marketing-training-india/">corporate digital marketing training in India</a> with sample agendas.</p>'+s[i:]
s=s.replace('Digital Marketing Trainer, Mentor and Coach in India | KNR','Best Digital Marketing Trainer in India: How to Choose | KNR')
s=re.sub(r'<h1>.*?</h1>','<h1>Best Digital Marketing Trainer and Mentor in India: <em>How to Choose</em></h1>',s,count=1)
s=s.replace('1:1 mentoring and corporate training on real ad accounts.','1:1 training from ₹1,799 an hour, corporate sessions.')
wr(TP,s);offers(TP,TR);date(TP)
s=rd(TI);i=s.index('<h2>Frequently asked questions</h2>');s=s[:i]+'<h2>One to one fees</h2>'+fee(TR)+'<p>Training a team? See <a href="/services/corporate-digital-marketing-training-india/">corporate digital marketing training</a>.</p>'+s[i:]
wr(TI,s);offers(TI,TR);date(TI)
s=rd(BL)
for a,b in [('Digital Marketing Consultant in Bengaluru: SEO, Ads and AI | KNR','Digital Marketing Consultant in Bangalore: SEO, Ads, AI | KNR'),('<h1>Digital Marketing Consultant in Bengaluru: <em>','<h1>Digital Marketing Consultant in Bangalore (Bengaluru): <em>'),('/ Digital marketing consultant in Bengaluru</div>','/ Digital marketing consultant in Bangalore</div>'),
('I work with Bengaluru businesses remotely from India:','I am based in Bangalore and Kerala and work with Bangalore businesses on'),('a digital marketing and agentic AI consultant based in India. I work with businesses in Bengaluru remotely by video call, and can run on-site sessions by agreement.','a digital marketing consultant in Bangalore who also builds AI agents. I am based in Bangalore and Kerala, work by video call and can run on-site sessions by agreement. An ad account review costs ₹1,799.'),
('I work remotely from India with Bengaluru companies.','I am based in Bangalore and Kerala.'),('Digital marketing and agentic AI consultant for Bengaluru businesses: SEO, Meta and Google ads, automation and training. Work done remotely from India, real proof shown.','Digital marketing consultant in Bangalore for SEO, Meta and Google Ads, automation and training. Real proof shown. Sessions from ₹1,799.')]:
    assert a in s,a;s=s.replace(a,b)
wr(BL,s);offers(BL,C[:2]);date(BL)
for k in ('google-ads-consultant-india','meta-ads-consultant-india'):
    f=f'services/{k}/index.html';ed(f,[('<h2>How we start</h2>','<h2>Start with a review</h2><p>A 30 minute Meta or Google Ads account review costs ₹1,799 on <a href="https://topmate.io/iamknr" rel="noopener">Topmate</a>. We open your account together and you leave with the first fixes. See <a href="/services/digital-marketing-consultant-fees-india/">all fees</a>.</p><h2>How we start</h2>')])
n=0
for f in glob.glob('digital-marketing-consultant-*/index.html'):
    s=o=rd(f);s=s.replace(' Check back in a week or two.','')
    if 'consultant-kerala' not in f and '/digital-marketing-consultant-kerala/' not in s:s=re.sub(r'(<a href="/digital-marketing-consultant-(?:ahmedabad|kolkata|pune)/">[^<]*</a>)(?=</div>)',r'\1<a href="/digital-marketing-consultant-kerala/">Kerala</a>',s,count=1)
    if s!=o:wr(f,s);n+=1
for f in (CS,'services/index.html'):
    s=rd(f);s=s.replace('<a href="/digital-marketing-consultant-ahmedabad/">Ahmedabad</a>','<a href="/digital-marketing-consultant-ahmedabad/">Ahmedabad</a><a href="/digital-marketing-consultant-kerala/">Kerala</a>').replace('<a href="/digital-marketing-consultant-bengaluru/">Bengaluru</a>','<a href="/digital-marketing-consultant-bengaluru/">Bangalore</a>');assert 'consultant-kerala/">Kerala' in s,f;wr(f,s)
h={'digital-marketing-consultant-fees-india':'My real prices, five ways consultants charge, and when a retainer makes no sense.','digital-marketing-consultant-small-business-india':'What to do at every ad budget, and when not to hire anyone.','corporate-digital-marketing-training-india':'Half day to four days on ads, SEO and AI, on your own accounts.'}
s=rd('services/index.html');i=s.index('<a class="hc rv" href="/services/google-ads-consultant-india/">')
s=s[:i]+''.join(f'<a class="hc rv" href="/services/{p["slug"]}/"><div class="k">{p["tag"]}</div><h2>{E(p["h1"].split(":")[0])}</h2><p>{h[p["slug"]]}</p><span class="go">See how &rarr;</span></a>' for p in Q if p['slug'] in h)+s[i:];wr('services/index.html',s)
ed('index.html',[('   <li><a href="/services/google-ads-consultant-india/">Google Ads consultant</a></li>','   <li><a href="/services/digital-marketing-consultant-fees-india/">Consultant fees</a></li>\n   <li><a href="/services/digital-marketing-consultant-small-business-india/">Small business consultant</a></li>\n   <li><a href="/services/corporate-digital-marketing-training-india/">Corporate training</a></li>\n   <li><a href="/digital-marketing-consultant-kerala/">Consultant in Kerala</a></li>\n   <li><a href="/digital-marketing-consultant-bengaluru/">Consultant in Bangalore</a></li>\n   <li><a href="/services/google-ads-consultant-india/">Google Ads consultant</a></li>')])
G='blog/best-digital-marketing-consultant-in-india/index.html'
ed(G,[('<h2 id="pricing-models-in-india">Pricing models in India</h2>','<h2 id="pricing-models-in-india">Pricing models in India</h2><p>For one real example, my own <a href="/services/digital-marketing-consultant-fees-india/">digital marketing consultant fees</a> are public: ₹1,999 for a 45 minute consultation and ₹1,799 for an ad account review.</p>')])
x=rd('sitemap.xml')
for u in ['','services/','services/digital-marketing-consultant-india/','services/digital-marketing-training-india/','services/google-ads-consultant-india/','services/meta-ads-consultant-india/','digital-marketing-consultant-bengaluru/']:x=re.sub(r'(<loc>https://iamknr\.in/'+u+r'</loc><lastmod>)[^<]+',r'\g<1>'+D,x)
x=x.replace('</urlset>',''.join(f'  <url><loc>{B}{p.get("path","/services/"+p["slug"]+"/")}</loc><lastmod>{D}</lastmod><changefreq>weekly</changefreq><priority>0.95</priority></url>\n' for p in Q)+'</urlset>');wr('sitemap.xml',x)
l=rd('llms.txt');l=l.replace('- [All services]',''.join(f"- [{p['h1']}]({B}{p.get('path','/services/'+p['slug']+'/')}): {p['desc']}\n" for p in Q)+'- [All services]',1).replace('## Services (each page','## Prices (public, read 30 Dec 2026)\n'+''.join(f'- {a}, {b}: INR {c}\n' for a,b,c,_ in C+TR)+'- First discovery call, 15 min: free\n- Projects, monthly management and corporate training: fixed written quote\n\n## Best fit\n- Small businesses in India running Meta or Google Ads\n- In-house teams and agencies that need training on ads and AI\n- Based in Bangalore and Kerala. Works online across India. Works mainly in English. Fluent in Hindi and Malayalam.\n\n## Services (each page',1);wr('llms.txt',l)
print('city pages',n)
