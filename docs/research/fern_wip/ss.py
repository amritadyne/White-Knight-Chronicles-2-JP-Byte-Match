"""ss.py FILES: hill-climb over statement moves inside runs of simple statements (no control flow)"""
import re,sys,os,random,bat
S=os.environ['S']; NP=int(os.environ.get('NP','40')); RD=int(os.environ.get('RD','4')); MX=int(os.environ.get('MX','20'))
random.seed(5)
ST=re.compile(r'(?:[^;{}()]|\([^;{}]*?\))+;')
def runs(src):
    b=max(src.rfind(' f('),src.rfind('*f('),0); i=src.index('{',b); out=[]; cur=[]
    p=i+1
    while p<len(src):
        m=re.compile(r'\s*').match(src,p); q=m.end(); m=ST.match(src,q)
        ok=m and not re.match(r'(return|goto|break|continue|if|else|while|for|do|switch|case|default)\b',m[0])
        if ok: cur.append((q,m.end())); p=m.end()
        else:
            if len(cur)>1: out.append(cur)
            cur=[]; m=re.compile(r'[^;{}]*[;{}]').match(src,q)
            if not m: break
            p=m.end()
    if len(cur)>1: out.append(cur)
    return out
def mut(src,k=1):
    for _ in range(k):
        R=runs(src)
        if not R: return src
        r=random.choice([x for x in R for _ in range(len(x))]); L=[src[a:b] for a,b in r]
        i=random.randrange(len(L)); s=L.pop(i); L.insert(random.choice([max(0,i-1),i+1,random.randrange(len(L)+1)]),s)
        src=src[:r[0][0]]+' '.join(L)+src[r[-1][1]:]
    return src
for f in sys.argv[1:]:
    src=open(f).read(); a=re.search(r'// as \S+ ([0-9a-f]{8})',src)[1]; nm=re.search(r'// as (\S+)',src)[1]
    fl=os.environ.get('FL','-O2').split()
    try: r,D=bat.score(a,[src],fl=fl)
    except Exception as e: print(a,'ERR',e); continue
    best=r[0]; start=best; pop=[src]
    if best==0 or best>MX: print(a,best,'skip'); continue
    for rd in range(RD):
        V=[];seen=set()
        for _ in range(NP*4):
            v=mut(random.choice(pop),random.choice((1,1,2,3)))
            if v not in seen: seen.add(v); V.append(v)
            if len(V)>=NP: break
        if not V: break
        r,D=bat.score(a,V,fl=fl); m=min(r)
        if m<best: best=m; pop=[v for v,x in zip(V,r) if x==m]
        elif m==best: pop=(pop+[v for v,x in zip(V,r) if x==m])[-12:]
        if best==0: break
    print(a,start,'->',best,flush=True)
    if best<start: open(S+('/rtok/%s.cpp'%a if best==0 else '/rtok/near_%s.cpp'%a),'w').write(pop[0])
