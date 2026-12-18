import re,sys,json,subprocess,os,hashlib
md,ogf,dl,outdir=sys.argv[1:]
og=json.load(open(ogf))
skip=('david.alvarezrosa.com','twitter.com/paulg','openintelligence.foundation')
t=open(md).read()
parts=re.split(r'(?m)^(?=## )',t)
n=0;out=[]
def fetch(u,k):
    p=f'{dl}/{k}'
    subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0','-o',p,u])
    ft=subprocess.run(['file','-b','--mime-type',p],capture_output=True,text=True).stdout.strip()
    if not ft.startswith('image/') or os.path.getsize(p)<3000: return None
    o=f'{outdir}/{k}.jpg'
    r=subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','75','--resampleWidth','900',p,'--out',o],capture_output=True)
    if r.returncode or not os.path.exists(o): return None
    return o
for sec in parts:
    h=sec.split('\n',1)[0]
    if not h.startswith('## ') or h[3:].strip() in ('封面圖','言論') or h.startswith('## AI 做的東西'):
        out.append(sec);continue
    ents=re.split(r'(?m)^(?=\d+、)',sec) if h[3:].strip()!='文摘' else [sec]
    new=[]
    for e in ents:
        urls=re.findall(r'\]\((https?://[^)\s]+)\)',e)
        u=next((x for x in urls if x in og and not any(s in x for s in skip)),None)
        if u and re.match(r'\d+、',e) or (u and h[3:].strip()=='文摘'):
            n+=1;k=f'{n:02d}'
            o=fetch(og[u],k)
            if o:
                img=f'\n![](../images/1/{k}.jpg)\n'
                if h[3:].strip()=='文摘':
                    e=re.sub(r'(（摘譯自[^\n]*\n)',lambda m:m.group(1)+img,e,1)
                else:
                    e=e.rstrip('\n')+'\n'+img+'\n'
                print('img',k,u)
            else: print('FAIL',u)
        new.append(e)
    out.append(''.join(new))
open(md,'w').write(re.sub(r'\n{3,}','\n\n',''.join(out)))
