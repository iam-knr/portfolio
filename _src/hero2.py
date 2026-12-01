import html
INK="#151210";RED="#d81e16";PAPER="#ebe7df";YEL="#ffd84a";GRY="#6d665b"
F="font-family=\"Arial,Helvetica,'Liberation Sans',sans-serif\""
e=html.escape
def T(x,y,s,size,fill=INK,w=900,anchor="start",ls=0,extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" {extra} {F}>{e(s)}</text>'
def lines(x,y,ls,size,fill=INK,gap=1.06,**k):
    return ''.join(T(x,round(y+i*size*gap),l,size,fill,**k) for i,l in enumerate(ls))
def frame(inner,tag,alt):
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630" role="img" aria-label="{e(alt)}">'
    o+=f'<rect width="1200" height="630" fill="{PAPER}"/>'
    o+=f'<rect x="14" y="14" width="1172" height="602" fill="none" stroke="{INK}" stroke-width="3"/>'
    o+=f'<rect x="56" y="48" width="118" height="42" fill="{INK}"/>'+T(70,79,"K",28,"#fff")+f'<rect x="93" y="54" width="32" height="30" fill="{RED}"/>'+T(100,79,"N",25,"#fff")+T(134,79,"R",28,"#fff")
    o+=T(192,76,tag.upper(),15,GRY,700,ls=2)
    o+=inner
    o+=T(56,586,"iamknr.in/blog",17,GRY,700)
    return o+'</svg>'
def chip(x,y,t,fill=YEL,tc=INK):
    w=len(t)*12+30
    return f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="19" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'+T(x+w/2,y+26,t,17,tc,800,"middle")
def stat(d):
    big,sub,head,chips=d['big'],d['strike'],d['head'],d['chips']
    o=f'<rect x="56" y="130" width="470" height="390" fill="{RED}" stroke="{INK}" stroke-width="4"/><rect x="70" y="144" width="470" height="390" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="2 8"/>'
    o+=T(291,round(300+d.get('bs',250)*0.33),big,d.get('bs',250),"#fff",900,"middle",-6)
    if sub:o+=T(291,470,sub,38,YEL,900,"middle")
    o+=lines(590,215,head,58,INK,1.06)
    y=215+len(head)*62+14
    o+=''.join(T(590,y+i*32,l,25,GRY,500) for i,l in enumerate(d.get('sub2',[])))
    x=590;yy=min(y+len(d.get('sub2',[]))*32+8,478)
    for c in chips:
        o+=chip(x,yy,c);x+=len(c)*12+46
    return o
def question(d):
    o=f'<circle cx="1010" cy="340" r="150" fill="{RED}" stroke="{INK}" stroke-width="4"/>'+T(1010,430,"?",290,"#fff",900,"middle")
    qs=76 if len(d['q'])<3 else 62
    o+=lines(56,200,d['q'],qs,INK,1.04)
    y=200+len(d['q'])*round(qs*1.04)+14
    o+=f'<rect x="56" y="{y}" width="{d.get("aw",640)}" height="{54*len(d["a"])+16}" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
    o+=''.join(T(76,y+46+i*54,l,34,INK,800) for i,l in enumerate(d['a']))
    return o
def vs(d):
    o=T(56,170,d['title'],54,INK)
    o+=f'<rect x="56" y="210" width="520" height="320" fill="{INK}"/><rect x="624" y="210" width="520" height="320" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
    o+=T(316,330,d['l'][0],46,"#fff",900,"middle")+T(316,385,d['l'][1],27,YEL,600,"middle")
    o+=T(884,330,d['r'][0],46,"#fff",900,"middle")+T(884,385,d['r'][1],27,"#fff",600,"middle")
    o+=f'<circle cx="600" cy="370" r="54" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'+T(600,388,"VS",46,INK,900,"middle")
    return o
def flow(d):
    o=lines(56,190,d['head'],70,INK,1.04)
    y0=190+len(d['head'])*74+30
    n=len(d['steps']);w=(1088-(n-1)*46)/n
    for i,s in enumerate(d['steps']):
        x=56+i*(w+46);hl=(i==d.get('hi',-1))
        fill=RED if hl else "#fff";tc="#fff" if hl else INK
        o+=f'<rect x="{x:.0f}" y="{y0}" width="{w:.0f}" height="120" fill="{fill}" stroke="{INK}" stroke-width="3.5"/>'
        o+=T(x+w/2,y0+50,str(i+1),34,YEL if hl else RED,900,"middle")+T(x+w/2,y0+92,s,26,tc,800,"middle")
        if i<n-1:o+=f'<path d="M{x+w+6:.0f},{y0+60} L{x+w+38:.0f},{y0+60}" stroke="{INK}" stroke-width="5"/><path d="M{x+w+30:.0f},{y0+48} L{x+w+42:.0f},{y0+60} L{x+w+30:.0f},{y0+72}" fill="none" stroke="{INK}" stroke-width="5"/>'
    if d.get('note'):o+=chip(56,y0+150,d['note'],YEL)
    return o
def checklist(d):
    o=f'<rect x="56" y="130" width="440" height="410" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
    o+=T(276,330,d['num'],210,"#fff",900,"middle",-6)+T(276,400,d['numlabel'],36,YEL,900,"middle")+T(276,452,d.get('numsub',''),22,"#fff",600,"middle")
    o+=lines(540,190,d['head'],56,INK,1.05)
    y=190+len(d['head'])*60+12
    for i,it in enumerate(d['items']):
        o+=f'<rect x="540" y="{y+i*58}" width="44" height="44" fill="{INK}"/>'+T(562,y+i*58+32,str(i+1),26,"#fff",900,"middle")+T(600,y+i*58+33,it,28,INK,700)
    return o
def svg(slug):
    d=H[slug];k=d['k']
    inner={'stat':stat,'q':question,'vs':vs,'flow':flow,'list':checklist}[k](d)
    return frame(inner,d['tag'],d['alt'])
H={
'meta-lead-generation-case-study-otp-verified-leads':dict(k='stat',tag='Meta Ads case study',big='-30%',bs=150,strike='₹733 → ₹511 per lead',head=['Cheap leads','were the','wrong leads.'],sub2=['Real spend, real numbers,','the bad months too.'],chips=['OTP verified','₹77,406 spent'],alt='Meta lead generation case study: cost per lead fell 30% from 733 to 511 rupees on OTP verified leads.'),
'seo-case-study-rank-1-google-15-days':dict(k='stat',tag='SEO case study',big='#1',bs=300,strike='in 15 days',head=['New site.','Zero authority.','Rank 1.'],sub2=['One query, and the','limits in writing.'],chips=['Google India','Honest limits'],alt='SEO case study: a new page reached rank 1 on Google India in 15 days, with the limits explained.'),
'what-is-agentic-ai':dict(k='q',tag='Agentic AI explained',q=['Is agentic AI','just a chatbot','with a new name?'],a=['No. It plans, uses tools','and checks its own work.'],aw=560,alt='Is agentic AI just a chatbot? No. It plans, uses tools and checks its own work.'),
'agentic-ai-in-marketing':dict(k='flow',tag='Agentic AI in marketing',head=['The agent does the work.','You approve it.'],steps=['Brief','Agent drafts','You approve','Goes live'],hi=2,note='Agents help. People decide.',alt='Agentic AI in marketing: the agent drafts, you approve before anything goes live.'),
'what-is-mcp-model-context-protocol':dict(k='flow',tag='MCP explained',head=['One standard to connect','AI to your tools.'],steps=['AI app','MCP','Your ads, CRM, files'],hi=1,note='No jargon version inside',alt='MCP, the Model Context Protocol, connects an AI app to your ads, CRM and files through one standard.'),
'n8n-ai-agents-marketing-automation':dict(k='flow',tag='n8n for marketing',head=['Automations you','can actually see.'],steps=['Trigger','AI agent','CRM','WhatsApp'],hi=1,note='Self-host it. See every step.',alt='An n8n workflow: trigger, AI agent, CRM and WhatsApp, with every step visible.'),
'ai-in-marketing':dict(k='vs',tag='AI in marketing',title='Who does what?',l=['AI does','drafts, reports, tests'],r=['You keep','facts, taste, decisions'],alt='AI in marketing: AI does drafts, reports and tests; you keep facts, taste and decisions.'),
'ai-in-advertising-meta-google-ads':dict(k='flow',tag='AI in advertising',head=['Let AI draft.','You approve the spend.'],steps=['Audit','AI drafts','You approve','Spend'],hi=2,note='Meta and Google Ads',alt='AI in advertising: AI audits and drafts, you approve the spend on Meta and Google Ads.'),
'ai-landing-page-development':dict(k='q',tag='AI landing pages',q=['Good ad.','Bad page.','Where do leads leak?'],a=['Offer, proof, speed,','form and tracking.'],aw=520,alt='Good ad, bad page: where do leads leak? Offer, proof, speed, form and tracking.'),
'best-agentic-ai-consultant-in-india':dict(k='list',tag='Buyer guide, India',num='9',numlabel='QUESTIONS',numsub='before you pay anyone',head=['Hiring an agentic','AI consultant?'],items=['Ask for a live demo','Ask what it can do alone','Start with a small pilot','Ask who owns the data'],alt='Nine questions to ask before you hire an agentic AI consultant in India.'),
'best-digital-marketing-consultant-in-india':dict(k='list',tag='Buyer guide, India',num='5',numlabel='THINGS',numsub='to ask for first',head=['Hiring a digital','marketing consultant?'],items=['An audit of your account','A tracking plan','Real ad account numbers','A paid trial first'],alt='Five things to ask a digital marketing consultant in India for before you hire.'),
'agentic-ai-vs-ai-agents-vs-generative-ai':dict(k='vs',tag='Agentic AI vs AI agents',title='3 terms. 1 big mix-up.',l=['Generative AI','makes text and images'],r=['Agentic AI','plans and finishes jobs'],alt='Generative AI makes text and images. Agentic AI plans and finishes jobs. AI agents sit between them.'),
'agentic-ai-for-indian-smes-automation-guide':dict(k='stat',tag='Agentic AI for Indian SMEs',big='30',bs=300,strike='days, one workflow',head=['Start with','one workflow.','Measure payback.'],sub2=['Draft mode first.','Real numbers after.'],chips=['Indian SMEs','Start small'],alt='Agentic AI for Indian SMEs: automate one workflow in 30 days and measure the payback.'),
'shika-ai-desktop-buddy-hobby-project':dict(k='flow',tag='Build log: Shika AI',head=['Hold a key. Talk.','Text lands at your cursor.'],steps=['Hold a key','Talk','Shika tidies','Text appears'],hi=2,note='Free. Runs on your machine.',alt='Shika AI: hold a key, talk, Shika tidies the text and it lands at your cursor, on your own machine.'),
'adcheck-meta-ad-rejection-checker-chrome-extension':dict(k='q',tag='Build log: AdCheck',q=['Meta ad','rejected again?'],a=['Check the wording','before you publish.'],aw=470,alt='AdCheck: catch Meta ad rejection reasons before you publish.'),
'programmatic-seo-wordpress-plugin-big-seo-programmatic':dict(k='q',tag='Build log: Big SEO',q=['One template.','Many pages.','Worth reading?'],a=['Unique text and launches','in small batches.'],aw=560,alt='Big SEO Programmatic: many pages from one template, each with unique text, launched in batches.'),
'backstep-updates-wordpress-plugin-rollback':dict(k='q',tag='Build log: Backstep',q=['Plugin update','broke your site?'],a=['Snapshot first. Roll back','if it breaks.'],aw=560,alt='Backstep Updates: snapshot before a plugin update and roll back if it breaks your site.'),
}
