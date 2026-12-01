import html
E = html.escape
CUR = {'india': ('₹', 'INR'), 'uae': ('AED ', 'AED'), 'saudi-arabia': ('SAR ', 'SAR'), 'oman': ('OMR ', 'OMR'), 'qatar': ('QAR ', 'QAR'), 'uk': ('£', 'GBP'), 'usa': ('$', 'USD')}
TZ = {'uae': ('Asia/Dubai', 'UAE'), 'saudi-arabia': ('Asia/Riyadh', 'Saudi Arabia'), 'oman': ('Asia/Muscat', 'Oman'), 'qatar': ('Asia/Qatar', 'Qatar'), 'uk': ('Europe/London', 'UK'), 'usa': ('America/New_York', 'US East Coast')}

def bars(title, note, rows, mx, unit='₹'):
    out = ''
    for lab, v, hl in rows:
        w = max(3, round(v / mx * 100))
        out += f'<div class="br"><span>{E(lab)}</span><div class="bt2"><i class="{"hl" if hl else ""}" style="--w:{w}%"></i></div><b>{unit}{v:,}</b></div>'
    return f'<figure class="chart rv"><figcaption><b>{E(title)}</b><small>{E(note)}</small></figcaption>{out}</figure>'

def charts():
    a = bars('Cost per lead by month, one Meta account', 'Jan to Jun was in-house. From July an agency ran it. OTP verified campaigns began on 19 October. Source: my Meta case study.',
             [('Jan to Jun', 144, 0), ('July', 655, 0), ('August', 1860, 0), ('September', 251, 0), ('October', 733, 1), ('November', 617, 1)], 1860)
    b = bars('OTP verified campaigns: cost per lead falling', 'Same account, windows of the OTP campaigns only. Fewer leads, each with a verified phone number.',
             [('19 to 31 Oct', 732, 1), ('1 to 24 Nov', 617, 1), ('Last 7 days', 511, 1)], 732)
    return f'<h2>The numbers behind the proof</h2><p>Charts drawn from the tables in my published Meta case study. One account, so treat them as an example, not a promise.</p><div class="charts">{a}{b}</div>'

def calc(slug):
    sym, code = CUR.get(slug, CUR['india'])
    india = slug not in CUR or slug == 'india'
    pre = ''
    if india:
        pre = '<div class="pre"><button type="button" data-cpl="127">Website form leads, ₹127</button><button type="button" data-cpl="542">Form leads, ₹542</button><button type="button" data-cpl="675">OTP verified, ₹675</button></div><small>Presets are cost per lead from my Meta case study. Your account will differ.</small>'
    d = {'india': (50000, 600, 40, 10, 15000)}.get(slug, (3000, 40, 40, 10, 800))
    return f'''<section class="calc rv" data-sym="{E(sym)}"><h2>Lead cost calculator</h2><p>Put in your own numbers to see what a month of ads could mean. It runs in your browser and nothing is sent anywhere.</p>{pre}
<div class="cg"><label>Monthly ad budget ({E(code)})<input type="number" inputmode="decimal" min="0" value="{d[0]}" data-k="b"></label>
<label>Cost per lead ({E(code)})<input type="number" inputmode="decimal" min="0" value="{d[1]}" data-k="c"></label>
<label>Leads that are qualified (%)<input type="number" inputmode="decimal" min="0" max="100" value="{d[2]}" data-k="q"></label>
<label>Qualified leads that buy (%)<input type="number" inputmode="decimal" min="0" max="100" value="{d[3]}" data-k="w"></label>
<label>Average sale value ({E(code)})<input type="number" inputmode="decimal" min="0" value="{d[4]}" data-k="v"></label></div>
<div class="co" aria-live="polite"><div><b data-o="leads">0</b><span>leads</span></div><div><b data-o="ql">0</b><span>qualified leads</span></div><div><b data-o="cu">0</b><span>customers</span></div><div><b data-o="cpc">0</b><span>cost per customer</span></div><div><b data-o="rev">0</b><span>revenue</span></div><div><b data-o="roas">0</b><span>revenue per 1 spent</span></div></div>
<small>These are your assumptions, not a forecast. Real results depend on your offer, follow up speed and market.</small></section>'''

def clock(slug):
    if slug not in TZ:
        return ''
    tz, nm = TZ[slug]
    return f'''<section class="clk rv" data-tz="{tz}" data-name="{E(nm)}"><h2>Time zones, India and {E(nm)}</h2><p>Calls are booked in the hours when both of us are in a normal working day (9 am to 6 pm).</p>
<div class="cc"><div><span>India now</span><b data-t="in">--:--</b></div><div><span>{E(nm)} now</span><b data-t="lo">--:--</b></div><div><span>Shared working hours (India time)</span><b data-t="ov">--</b></div></div>
<div class="tb" role="img" aria-label="24 hour bar of shared working hours"></div><small>The bar shows 24 hours of the day in India time. The coloured part is when both of us are in working hours. Daylight saving is handled by your browser.</small></section>'''

def tools(slug, is_country):
    return charts() + calc(slug) + (clock(slug) if is_country else '')
