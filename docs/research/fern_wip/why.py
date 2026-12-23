import re,collections,sys,os,struct,signal
from common import *
from multiprocessing import Pool
import lift as L
o=Original();F=load_functions();AR=L.arity_finder(o,F)
def T(*a): raise TimeoutError()
def job(a):
    n=F[a]; L.WHY=collections.Counter(); signal.signal(signal.SIGALRM,T); signal.alarm(15)
    try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n)),AR)
    except TimeoutError: return a,'slow'
    except Exception as e: return a,'exc '+repr(e)[:60]
    finally: signal.alarm(0)
    if r: return a,''
    return a,'; '.join(L.WHY) or 'none'
if __name__=='__main__':
    M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
    A=[]; MAX=int(os.environ.get('MAX','2500'))
    for a,n in F.items():
        if a in M or n>MAX: continue
        W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4])
        if os.environ.get('ALL') or any(w>>26==4 and w&0x7ff!=1220 for w in W): A.append(a)
    A.sort(key=lambda a:F[a]); C=collections.defaultdict(list)
    with Pool(int(os.environ.get('WKC2_JOBS','2'))) as p:
        for a,w in p.imap_unordered(job,A,chunksize=4): C[w].append(a)
    print(len(A),'ok',len(C.pop('',[])))
    for w,v in sorted(C.items(),key=lambda x:-sum(F[a] for a in x[1]))[:40]: v.sort(key=lambda a:F[a]); print(len(v),sum(F[a] for a in v),w[:90],' '.join('%08x/%d'%(a,F[a]) for a in v[:5]))
