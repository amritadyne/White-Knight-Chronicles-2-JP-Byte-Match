"""rt4.py FILES: toggle integer parameter types of callees and of f itself, log globals' type, combined with rt2/rt3 toggles"""
import rt2,rt3,bat,re,os,sys,random,itertools
from rt2 import S,ST,PR,DONE
INT={'int':'i','u32':'j','unsigned int':'j','s64':'x','u64':'y','short':'s','s16':'s','u16':'t','unsigned short':'t','char':'c','s8':'a','u8':'h','bool':'b','signed char':'a','unsigned char':'h','unsigned':'j','unsigned long long':'y','long long':'x'}
ALT={'int':['u32'],'u32':['int'],'unsigned int':['int'],'unsigned':['int'],'s64':['int','u32'],'u64':['u32','int'],'short':['int','u16'],'s16':['int','u16'],'u16':['u32','int','s16'],'u8':['u32','int','bool'],'bool':['int','u8'],'s8':['int'],'unsigned short':['u32','int']}
FD=re.compile(r'(?m)^(?!static|struct|typedef|extern|//|#)(?P<r>[A-Za-z_][\w ]*?[ *]+)f\((?P<a>[^{}]*)\)(?: const)? \{')
TK=re.compile(r'(?:[PRK])*(?:S\d*_|\d+|[a-z])')
def toks(m):
    o=[];i=0
    while i<len(m):
        t=TK.match(m,i)
        if not t: return None
        e=t.end(); s=t[0]; d=re.search(r'\d+$',s)
        if d and not s.endswith('_'): e+=int(d[0])
        o.append(m[i:e]); i=e
    return o
def tog(src):
    """list of (label, fn(src)->src)"""
    T=[]
    for rx in (PR,ST):
        for m in rx.finditer(src):
            if m['ty'].strip() in ('return','else'): continue
            ps=[p.strip() for p in m['a'].split(',')]
            for k,p in enumerate(ps):
                q=re.sub(r' \w+$','',p) if re.sub(r' \w+$','',p) in ALT else p
                for n in ALT.get(q,()):
                    o=m[0]; np=list(ps); np[k]=p.replace(q,n,1)
                    i=o.index('('+m['a']+')',o.index(m['n']))
                    T.append((o,o[:i]+'('+', '.join(np)+')'+o[i+len(m['a'])+2:]))
    for t in ('int','u32','void*'):
        s=re.sub(r'extern (?:const )?(?:int|u32|void ?\*|unsigned int|void) ?\*?(g_014(?:3156c|31570|324a8|3156c)_)\[\]',lambda m:'extern %s %s[]'%(t if t!='void*' else 'void*',m[1]),src)
        s=re.sub(r'(fn_00(?:aa5d44|ab5c10|aa5b28))\((?:int|u32|void ?\*|void|const void\*),',lambda m:m[1]+'('+t+',',s)
        s=re.sub(r'(fn_00(?:aa5d44|ab5c10))\((?:\([^()]*\))?(g_014\w+_)',lambda m:'%s((%s)%s'%(m[1],t,m[2]),s)
        if s!=src: T.append((None,s,t))
    m=[x for x in FD.finditer(src)]
    if m:
        m=m[-1]; mg=re.search(r'// as \._Z1f(\S+) ([0-9a-f]{8})',src)
        if mg and m['a'].strip():
            tk=toks(mg[1]); ps=[p.strip() for p in m['a'].split(',')]
            if tk and len(tk)==len(ps):
                for k,p in enumerate(ps):
                    x=re.match(r'(?:const )?(.+?) (\w+)$',p)
                    if x and x[1] in ALT and tk[k]==INT[x[1]]:
                        for n in ALT[x[1]]:
                            np=list(ps); np[k]=n+' '+x[2]; nt=list(tk); nt[k]=INT[n]
                            T.append((m[0],m[0].replace('('+m['a']+')','('+', '.join(np)+')'),(mg[0],'// as ._Z1f%s %s'%(''.join(nt),mg[2]))))
        r=m['r'].strip()
        for n in {'int':['u32','s64','bool'],'u32':['int','void*'],'bool':['int'],'s64':['int'],'void*':['u32']}.get(r,()):
            if n=='void*': continue
            if r.endswith('*'): continue
            T.append((m[0],m[0].replace(m['r'],n+' ',1)))
    return T
def app(src,ch):
    s=src
    for c in ch:
        if c[0] is None:
            t=c[2]
            s=re.sub(r'extern (?:const )?(?:int|u32|void ?\*|unsigned int|void) ?\*?(g_014(?:3156c|31570|324a8)_)\[\]',lambda m:'extern %s %s[]'%(t,m[1]),s)
            s=re.sub(r'(fn_00(?:aa5d44|ab5c10|aa5b28))\((?:int|u32|void ?\*|void|const void\*),',lambda m:m[1]+'('+t+',',s)
            s=re.sub(r'(fn_00(?:aa5d44|ab5c10))\((?:\([^()]*\))?(g_014\w+_)',lambda m:'%s((%s)%s'%(m[1],t,m[2]),s); continue
        s=s.replace(c[0],c[1],1)
        if len(c)>2: s=s.replace(c[2][0],c[2][1])
    return s
def variants(src,cap=400):
    T=tog(src)+rt3.tog_flat(src); r=[app(src,[t]) for t in T]
    two=list(itertools.combinations(T,2)); random.Random(3).shuffle(two); r+=[app(src,list(c)) for c in two[:200]]
    b=[app(src,[t]) for t in T]; random.Random(4).shuffle(b)
    for x in b[:10]: r+=rt2.variants(x,30)[:20]
    seen={src};o=[]
    for x in r:
        if x not in seen: seen.add(x); o.append(x)
    return o[:cap]
rt3.tog_flat=lambda s:[c for t in rt3.tog(s) for c in t]
def go(f):
    src=open(f).read(); a=re.search(r'([0-9a-f]{8})(?=\.cpp)',f)[1]
    if a in DONE: return a,0,0
    m0=re.match(r'// flags (.*)',src)
    fl=os.environ.get('FLX'); fl=fl.split() if fl else m0[1].split() if m0 else (['-O3','-fno-strict-aliasing','-fno-exceptions'] if '00c80000'<=a<'01000000' else ['-O2'])
    b=b0=bat.score(a,[src],fl=fl)[0][0]
    if b in(0,999) or b>int(os.environ.get('MX','60')): return a,b,b
    for rnd in range(int(os.environ.get('RND','3'))):
        try: v=variants(src)
        except Exception as e: return a,b0,b
        if not v: break
        s,_=bat.score(a,v,fl=fl,w=1); m=min(s)
        if m>=b: break
        b=m; src=v[s.index(m)]
        if m==0: break
    if b<b0: open((S+'/rtok/%s.cpp' if b==0 else S+'/rtok/near_%s.cpp')%a,'w').write(src)
    return a,b0,b
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(int(os.environ.get('NP','4'))) as p:
        for a,b,m in p.imap_unordered(go,sys.argv[1:]):
            if m<b: print(a,b,'->',m,flush=True)
    print('done')
