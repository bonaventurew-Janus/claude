import markdown, re, sys
src, out = sys.argv[1], sys.argv[2]
kicker = sys.argv[3] if len(sys.argv)>3 else 'OFFICE OF THE CEO · DAILY MEETING BRIEF'
subline = sys.argv[4] if len(sys.argv)>4 else 'Prepared for Bonaventure Wong, Co-Founder and Global CEO. All times HKT.'
md = open(src).read()
# drop the H1 + intro line (rendered in hero instead)
lines = md.split('\n')
title = lines[0].lstrip('# ').strip()
md = '\n'.join(lines[1:])
md = re.sub(r'^(Prepared for|Compounded from).*\n', '', md, count=1, flags=re.M)
md = re.sub(r'(?m)^(?!\s*[-|]|\s*$)(.+)\n(?=- )', r'\1\n\n', md)
html = markdown.markdown(md, extensions=['tables'])
labels = ['Person','Their commitments','What I owe','Commitments ledger','Wins to acknowledge','Concerns and blockers','Development','Since last 1-1','Three things to settle','Date drift','Talking points for','Source notes','Where we stand','The day at a glance','Three things that matter most today','Who\'s involved','Since last contact','Open items','Suggested actions','Suggested use','Attendees','Recently completed','Talking points','Relationship history','The offer on the table','Watch out for','Since last RoundTable','Since last meeting','Type','Source notes']
def lab(m):
    t = m.group(1)
    plain = re.sub('<.*?>','',t)
    for l in labels:
        if plain.startswith(l):
            if ':' in plain and not plain.rstrip().endswith(')') and plain.split(':',1)[1].strip():
                k, v = t.split(':',1)
                k = re.sub('</?strong>','',k)
                return f'<p class="kv"><span class="label">{k}</span>{v}</p>'
            return f'<p class="label">{re.sub("</?strong>","",t)}</p>'
    return m.group(0)
html = re.sub(r'<p>(.*?)</p>', lab, html, flags=re.S)
# callouts
html = re.sub(r'(<p class="label">Three things that matter most today</p>\s*<ul>.*?</ul>)', r'<div class="callout gold">\1</div>', html, flags=re.S)
html = re.sub(r'(<p class="label">Three things to settle[^<]*</p>\s*<ul>.*?</ul>)', r'<div class="callout gold">\1</div>', html, flags=re.S)
html = re.sub(r'(<p class="label">Talking points for[^<]*</p>\s*<ul>.*?</ul>)', r'<div class="callout talk">\1</div>', html, flags=re.S)
html = re.sub(r'(<p class="label">Date drift[^<]*</p>\s*<ul>.*?</ul>)', r'<div class="callout warn">\1</div>', html, flags=re.S)
html = re.sub(r'(<p class="label">Watch out for</p>\s*<ul>.*?</ul>)', r'<div class="callout warn">\1</div>', html, flags=re.S)
html = re.sub(r'(<p class="label">Talking points</p>\s*<ul>.*?</ul>)', r'<div class="callout talk">\1</div>', html, flags=re.S)
# sections: hr -> page break; number h2
n = [0]
def h2(m):
    n[0]+=1
    t = m.group(1)
    sep = ' · ' if ' · ' in t else ' - '
    tm, _, rest = t.partition(sep)
    if not rest:
        t2 = re.sub(r'^\d+\.\s*','',t)
        return f'<h2><span class="num">{n[0]:02d}</span><span class="ttl" style="flex-basis:auto">{t2}</span></h2><div class="rule"></div>'
    return f'<h2><span class="num">{n[0]:02d}</span><span class="time">{tm}</span><span class="ttl">{rest or t}</span></h2><div class="rule"></div>'
html = re.sub(r'<h2>(.*?)</h2>', h2, html)
html = html.replace('<hr />', '<div class="pb"></div>')
html = html.replace('<td><strong>Key external</strong></td>','<td><span class="pill">Key external</span></td>')
html = html.replace('<td>Key external</td>','<td><span class="pill">Key external</span></td>').replace('<td>Overdue reply</td>','<td><span class="pill red">Overdue reply</span></td>')
date = title.split(':',1)[1].strip() if ':' in title else title
for k,c in [('On track','ok'),('At risk','amber'),('Off track','red'),('No date','grey'),('Done','ok'),('1-1','')]:
    html = html.replace(f'<td>{k}</td>', f'<td><span class="pill {c}">{k}</span></td>')
import os
css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'janus.css')).read()
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<section class="hero"><div class="kicker">{kicker}</div>
<div class="grule"></div><h1>{date}</h1><div class="grule"></div>
<p class="sub">{subline}</p>
<p class="conf">CONFIDENTIAL · INTERNAL USE ONLY</p></section>
<main>{html}</main></body></html>'''
open(out,'w').write(page)
