import os,re,glob,swd,bat
import itertools; CT=itertools.count(1)
from multiprocessing.pool import ThreadPool
S=os.environ['S']; M=set(open(S+'/m_new.txt').read().split())
from bls import F
FF={('%08x'%k if isinstance(k,int) else k):v for k,v in F.items()}
def sc(f):
    s=open(f).read(); h=s[:600]
    A=['%08x'%int(x,16) for x in re.findall(r'\b(?:00)?([0-9a-f]{6}|10[0-9a-f]{5})\b',' '.join(l for l in h.split('\n') if l.startswith('//')))]
    A=[a for a in A if a in FF]
    m=re.search(r'// flags: (.*)',s); fl=m.group(1).split() if m else ['-O3','-fno-strict-aliasing','-fno-exceptions']
    open_=[a for a in A if a not in M]
    if not open_: return (f,'done')
    names=set(re.findall(r'\bfn_(00[0-9a-f]{6}|01[0-9a-f]{6})\b',s))
    out=[]
    for a in open_:
        T=bat.target(a); best=(9999,)
        for sy in ['fn_'+a,'_Z1fPv']+[m for m in re.findall(r'^(?:[\w:<>*& ]+ )?(\w+)\(',s,re.M)][-4:]:
            try: q=swd.compf(sy,next(CT),s,fl)
            except TypeError: q='x'
            if q!='x' and q[1]: best=min(best,(bat.sc(T,q[1]),sy,len(q[1])))
        out.append((a,FF[a],len(T),best))
    return (f,out)
for r in ThreadPool(4).map(sc,sorted(glob.glob('docs/research/hk_leads/*.cpp'))):
    if r[1]!='done': print(os.path.basename(r[0]),r[1])
