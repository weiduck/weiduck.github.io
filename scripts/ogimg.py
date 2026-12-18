import re,sys,subprocess,os,html
md,out=sys.argv[1:]
t=open(md).read()
links=[]
for m in re.finditer(r'\]\((https?://[^)\s]+)\)',t):
    u=m.group(1)
    if u.startswith('../') or 'news.ycombinator.com' in u: continue
    if u not in links: links.append(u)
def get(u,ua='Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130 Safari/537.36'):
    r=subprocess.run(['curl','-sL','-m','20','-A',ua,u],capture_output=True)
    return r.stdout
res={}
for u in links:
    img=None
    m=re.match(r'https://github.com/([^/]+/[^/#?]+)',u)
    if m: img='https://opengraph.githubassets.com/1/'+m.group(1)
    else:
        h=get(u)[:400000].decode('utf8','ignore')
        for pat in [r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)',r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image',r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)']:
            mm=re.search(pat,h)
            if mm: img=html.unescape(mm.group(1)); break
        if img and img.startswith('/'):
            from urllib.parse import urljoin; img=urljoin(u,img)
    print(('OK ' if img else '-- ')+u+' -> '+str(img))
    if img: res[u]=img
import json;json.dump(res,open(out,'w'),indent=1)
