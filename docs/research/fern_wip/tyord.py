"""tyord.py [-t SECS] ADDR=FILE...: joint random walk over the types of struct members (pointer, int, s64/u64: they
decide what the scheduler may reorder) and the order of runs of simple statements. Keeps ties, so it can cross plateaus."""
import sys,re,random,time,os
from fx import *
T=60; av=sys.argv[1:]; sys.argv=sys.argv[:1]
if av and av[0]=='-t': T=float(av[1]); av=av[2:]
W4=['u32','int','void*']; W8=['u64','s64']
ST=r'(?:[\w>.\[\]()*&-]+ = [^;{}?]*;|\w+\([^;{}]*\);|(?:\+\+|--)[\w>.-]+;|[\w>.-]+(?:\+\+|--);)'
def split(s):
    """returns a list of parts: str or ['T',choices,cur] or ['R',[stmts]]"""
    P=[]
    def lit(x): P.append(x)
    out=[]; i=0
    for m in re.finditer(r'^struct [^\n]*$',s,re.M):
        out.append((m.start(),m.end(),'S'))
    pos=0
    for a,b,_ in out:
        code(s[pos:a],P); line=s[a:b]; q=0
        for m in re.finditer(r'(?<=[{;] )(volatile )?(u32|int|void\*|u64|s64|s32|const void\*|const char\*) ([\w, ]+);',line):
            lit(line[q:m.start()])
            t=m[2]; ch=W8 if t in W8 else W4+([t] if t not in W4 else [])
            names=[x.strip() for x in m[3].split(',')]
            if len(names)>4 or any(re.match(r'z\d*$|y\d*$|pad',x) for x in names): lit(m[0])
            else:
                for n in names: lit(' '+(m[1] or '')); P.append(['T',ch,t]); lit(' %s;'%n)
            q=m.end()
        lit(line[q:]); pos=b
    code(s[pos:],P); return P
def code(x,P):
    q=0
    for m in re.finditer(r'(?:%s ?){2,}'%ST,x):
        L=[y.strip() for y in re.findall(ST,m[0])]
        if len(L)>12 or 'return' in m[0]: continue
        P.append(x[q:m.start()]); P.append(['R',L,None]); q=m.end()
    P.append(x[q:])
def join(P): return ''.join(p if isinstance(p,str) else p[2] if p[0]=='T' else ' '.join(p[1])+' ' for p in P)
def mut(P,k):
    P=[p if isinstance(p,str) else [p[0],list(p[1]),p[2]] for p in P]; idx=[i for i,p in enumerate(P) if not isinstance(p,str)]
    for _ in range(k):
        i=random.choice(idx); p=P[i]
        if p[0]=='T': p[2]=random.choice(p[1])
        else:
            L=p[1]; a=random.randrange(len(L)); st=L.pop(a); L.insert(random.randrange(len(L)+1),st)
    return P
def one(a,s,T):
    s=re.sub(r'\n// as.*','',s); s=re.sub(r'^#include.*\n','',s,flags=re.M); P=split(s)
    n=[sum(1 for p in P if not isinstance(p,str) and p[0]==k) for k in 'TR']
    if not sum(n): print(a,'nothing to vary'); return
    r,_=bat.score(a,[join(P)+'\n// as ._Z1f 0']); b=b0=r[0]; pool=[P]; seen=set(); t=time.time(); g=0
    while time.time()-t<T:
        B=[]
        for _ in range(600):
            Q=mut(random.choice(pool),random.choice((1,1,2,2,3,4,6))); j=join(Q)
            if j in seen: continue
            seen.add(j); B.append((Q,j))
            if len(B)>=120: break
        if not B: break
        r,_=bat.score(a,[j+'\n// as ._Z1f 0' for _,j in B]); m=min(r)
        if m<b: b=m; pool=[]
        if m==b: pool+=[q for (q,_),x in zip(B,r) if x==b]; pool=pool[-40:]
        if b==0: break
    print(a,b0,'->',b,n,len(seen),'KEPT' if b==0 else '')
    open(S+'/keep/ty_%s.cpp'%a,'w').write(join(pool[-1]))
    if b==0: F.clear(); add(a,[join(pool[-1])]); run(60)
for p in av:
    a,f=p.split('=')
    if os.path.exists(S+'/hkok/%s.cpp'%a): continue
    try: one(a,open(f).read(),T)
    except Exception as e: print(a,'ERR',repr(e))
