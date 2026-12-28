# wrw.py FN ADDR SECS SEED FILES...: random wrapper depths on every inline member function
import sys; MR9=sys.argv[1:]; sys.argv=['x','1']
import random,time; from swd import *; from wrl import layer
fn,a,secs,seed=MR9[0],MR9[1],float(MR9[2]),int(MR9[3]); FS=[open(f).read() for f in MR9[4:]]; T=bat.target(a); rnd=random.Random(seed); t0=time.time()
def names(s):
    i=s.index('struct cache {'); L=[]
    for m in re.finditer(r'\n    (?:static )?[\w\*]+(?: \w+)*[ \*]+(\w+)\(([^)]*)\)(?: const)? \{',s):
        if m[1] not in L and len(re.findall(r'(?<!\w)%s\('%m[1],s))>1 and m[1] not in ('grow','reserve','insert') and not re.search(r'_\d$',m[1]): L.append(m[1])
    return L
NM=[names(s) for s in FS]; print(NM[0])
pop=[(9999,i,()) for i in range(len(FS))]; seen={}; k=0
def mk(i,d):
    s=FS[i]
    for n,v in d:
        s=layer(s,n,v)
        if s is None: return None
    return s
def g(z):
    q,(i,d)=z; s=mk(i,d)
    if s is None: return 9999,i,d
    r=compf(fn,q,s,['-O2']); return ((9999 if r=='x' or isinstance(r,str) else bat.sc(T,r[1])),i,d)
R=[(9999,0,())]
with ThreadPoolExecutor(4) as ex:
    while time.time()-t0<secs and R[0][0]:
        J=[]
        if not seen: J=[(i,()) for i in range(len(FS))]
        while len(J)<48:
            z=rnd.choice(R[:30]) if len(seen)>200 and rnd.random()<.8 else (0,rnd.randrange(len(FS)),())
            d=dict(z[2])
            for _ in range(rnd.choice((1,1,2,3))): d[rnd.choice(NM[z[1]])]=rnd.choice((0,1,1,2,2,3,4,5,7,9))
            J.append((z[1],tuple(sorted((n,v) for n,v in d.items() if v))))
        J=[j for j in dict.fromkeys(J) if j not in seen]
        for r in ex.map(g,enumerate(J)): seen[r[1:]]=r[0]; R.append(r)
        rnd.shuffle(R); R.sort(key=lambda x:x[0])
print(a,len(seen),[r for r in R[:3]]); s=mk(*R[0][1:]); open(S+'/fam_%sw_%03d.cpp'%(a,R[0][0]),'w').write(s)
