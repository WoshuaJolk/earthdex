"""USGS volcano notices to one JSON. usage: hvo_levels.py OUT.json PAGES_DIR
PAGES_DIR holds p0.json, p1.json, ... saved with curl from https://volcanoes.usgs.gov/hans-public/api/search/search
(POST {"obsAbbr":"hvo","noticeTypeCd":"","volcCd":"hi3","startUnixtime":1766534400,"endUnixtime":"","searchText":"","pageIndex":N})"""
import json,re,html,sys,glob,collections
o={}
for f in glob.glob(sys.argv[2]+'/p*.json'):
    try: n=json.load(open(f)).get('noticeData') or []
    except Exception as e: print(f,e); continue
    for x in n:
        t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x['noticeHtml']))); a=re.search(r'Current Volcano Alert Level: (\w+)',t)
        s=re.search(r'Summary: ?(.{0,450})',t)
        o[x['sentUtc']+x['noticeTypeCd']]=dict(t=x['sentUtc'],type=x['noticeTypeCd'],level=a and a.group(1),sum=s.group(1) if s else t[300:700],text=t)
o=sorted(o.values(),key=lambda x:x['t']); json.dump(o,open(sys.argv[1],'w'))
print(len(o),collections.Counter((x['type'],x['level']) for x in o))
p=None
for x in o:
    if x['level']!=p: print(x['t'],x['type'],x['level'],x['sum'][:170]); p=x['level']
