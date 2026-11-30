"""Lists every piece of visible text and translatable attribute in the English pages."""
import sys, os, re, json
from html.parser import HTMLParser
os.chdir(sys.argv[1])
ATTRS = {'alt', 'aria-label', 'placeholder', 'data-ok', 'title'}
SKIP = re.compile(r'^[\s\d+·/–—\-:.,%()&;@]*$|^\+251|@milabitrading|^https?:')
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.out=[]; s.skip=0
    def handle_starttag(s, tag, a):
        a=dict(a)
        if tag in ('script','style'): s.skip+=1
        for k in ATTRS:
            if a.get(k): s.out.append(a[k].strip())
        if tag=='meta' and a.get('name')=='description' or a.get('property') in ('og:title','og:description'): s.out.append(a['content'].strip())
    def handle_endtag(s, tag):
        if tag in ('script','style'): s.skip-=1
    def handle_data(s, d):
        if not s.skip and d.strip(): s.out.append(' '.join(d.split()))
seen=[]
for f in sorted(x for x in os.listdir('.') if x.endswith('.html')):
    p=P(); p.feed(open(f,encoding='utf-8').read())
    for t in p.out:
        if t and not SKIP.match(t) and t not in seen: seen.append(t)
json.dump(seen, open(sys.argv[2],'w'), ensure_ascii=False, indent=0)
print(len(seen), 'strings,', sum(len(x) for x in seen), 'chars')
