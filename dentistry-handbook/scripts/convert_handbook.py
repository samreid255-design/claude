import sys, os, re
from bs4 import BeautifulSoup
from markdownify import markdownify as md
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir(src)):
    if not f.startswith('s') or not f.endswith('.html') or f=='search.html': continue
    soup = BeautifulSoup(open(os.path.join(src,f),encoding='utf8').read(),'html.parser')
    main = soup.find('main')
    for t in main.select('.pager,.toc,.dk,.hero-search'): t.decompose()
    for svg in main.find_all('svg'):
        parts=[' '.join(t.get_text(' ',strip=True).split()) for t in svg.find_all('text')]
        parts=[x for x in parts if x]
        p=soup.new_tag('p'); p.string='Diagram labels: '+' | '.join(parts) if parts else ''
        svg.replace_with(p)
    for t in main.find_all(['script','style','nav','form']): t.decompose()
    for fl in main.select('.flag'):
        fl.replace_with(f" [{fl.get_text(strip=True)}]")
    for d in main.select('details.qa'):
        s = d.find('summary'); q = s.get_text(' ',strip=True); s.decompose()
        new = soup.new_tag('div'); p = soup.new_tag('p'); b=soup.new_tag('strong'); b.string='Viva Q: '+q; p.append(b); new.append(p)
        for c in list(d.children): new.append(c)
        d.replace_with(new)
    for fc in main.find_all('figcaption'):
        fc.insert(0, 'Diagram: ')
    text = md(str(main), heading_style='ATX', bullets='-', strip=['a','img'])
    text = re.sub(r'\n{3,}', '\n\n', text).strip()+'\n'
    name = f[:-5]+'.md'
    open(os.path.join(out,name),'w',encoding='utf8').write(text)
    print(name, len(text))
