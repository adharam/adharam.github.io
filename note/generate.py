"""python3 note/generate.py [--check-links]"""
import json, re, sys
from html import escape as e
from pathlib import Path
from urllib.parse import unquote,urlsplit

here = Path(__file__).resolve().parent
root = here.parent
def read(name):
    return (here/name).read_text(encoding='utf8')

data = json.loads(read('articles.json'))
courses = json.loads(read('courses.json'))
cats = data['categories']
articles = {}
formats = ('pdf','overleaf','html')

def check(ok, message):
    if not ok:
        raise ValueError(message)

def validate(url):
    check(url.startswith(('./','https://','http://')),url)
    if '--check-links' in sys.argv and url.startswith('./'):
        check((root/unquote(urlsplit(url).path)).is_file(),'ファイルなし '+url)

for a in data['articles']:
    key = a['id']
    check(re.fullmatch('[a-z0-9-]+',key) and key not in articles,'ID不正・重複 '+key)
    check(a['title'].strip() and a['categories'] and set(a['categories']) <= cats.keys(),key)
    check(set(a)<=set(formats)|{'title','id','categories','event'},key+' 未知の項目')
    for f in formats:
        if f in a:
            validate(a[f])
    if 'event' in a:
        validate(a['event'][0])
    articles[key] = a

def link(url,label):
    return f'<a href="{e(url)}"><span class="s7"><b>{e(label)}</b></span></a>'

def row(a,full=False,reason=''):
    content = e(a['title'])
    links = [link(a[f],'link of '+f) for f in formats if f in a]
    if not links:
        links.append('準備中')
    if full and 'event' in a:
        url,label,after = a['event']
        links.append(link(url,label)+e(after))
    content += ''.join(' ('+x+')' for x in links)
    anchor = ' id="article-'+a['id']+'"' if full else ''
    note = '<span class="reason">'+e(reason)+'</span>' if reason else ''
    return f'<li class="li5"{anchor}><span class="s2"><b> {content}</b></span>{note}</li>'

out = ['<div id="catalog">','<details id="courses"><summary>学習経路（目的に応じたノートの読み方）</summary>']
for i,c in enumerate(courses):
    out.append(f'<details><summary>{chr(65+i)}．{e(c["title"])}</summary><p>{e(c["intro"])}</p><ol>')
    used=set()
    for step in c['steps']:
        key=step['id']
        check(key in articles and key not in used,'経路ID不正 '+key)
        used.add(key)
        a=articles[key]
        check(any(f in a for f in formats),'準備中 '+key)
        out.append(row(a,reason=step['reason']))
    out.append('</ol></details>')
out.append('</details><details id="fields"><summary>分野別目次</summary><p>複数の分野に関係するノートは，各分野に掲載しています．</p>')
for i,(tag,title) in enumerate(cats.items(),1):
    group=[a for a in articles.values() if tag in a['categories']]
    out.append(f'<details><summary>{i}．{e(title)}（{len(group)}件）</summary><ul>')
    out.extend(row(a) for a in group)
    out.append('</ul></details>')
out.append('</details><details id="all" open><summary>記事一覧</summary><ol>')
out.extend(row(a,full=True) for a in articles.values())
out.append('</ol></details></div>')
template=read('template.html')
check(template.count('{{INDEX}}')==1,'テンプレート不正')
page=template.replace('{{INDEX}}','\n'.join(out))
tmp=root/'note.html.tmp'
tmp.write_text(page,encoding='utf8')
tmp.replace(root/'note.html')
print(len(articles),'項目',len(cats),'分野',len(courses),'経路')
