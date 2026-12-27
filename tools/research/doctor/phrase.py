"""Which matched functions contain the same code as this one?  python tools/research/doctor/phrase.py ADDR... 
Windows of N instructions, registers renamed by first use, calls/branches/TOC offsets dropped."""
import sys,struct,json,pickle,time; sys.path[:0]=['tools']
from pathlib import Path
from collections import Counter,defaultdict
from common import load_functions,Original
N=8; F=load_functions(); O=Original(); PK=Path('build/doctor/phrase.pkl')
def words(a): return struct.unpack(f'>{F[a]//4}I',O.read(a,F[a]))
def tok(w):
    """(kind, register fields) with position-independent bits only"""
    p=w>>26; r=lambda s:w>>s&31
    if p==18: return ('b',w&1),()
    if p==16: return ('bc',w>>21&31,w>>16&3),()
    if p in (32,58) and r(16)==2: return ('toc',),(r(21),)
    if p in (24,25,26,27,28,29): return (p,w&0xffff),(r(21),r(16))
    if p in (10,11): return (p,w&0xffff),(r(16),)
    if p in (20,21,23): return (p,w&0x7ff,w>>11&31),(r(21),r(16))
    if p==31: return (31,w&0x7ff),(r(21),r(16),r(11))
    if p==30: return (30,w&0xffff),(r(21),r(16))
    if p in (59,63): return (p,w&0x3f),(32+r(21),32+r(16),32+r(11),32+r(6))
    if p==4: return (4,w&0x3f),(64+r(21),64+r(16),64+r(11),64+r(6))
    if 48<=p<56: return (p,w&0xffff),(32+r(21),r(16))
    return (p,w&0xffff),(r(21),r(16))
def frame(w):
    p=w>>26; return w in (0x60000000,0x4e800020,0x7c0802a6,0x7c0803a6) or p in (58,62) and w>>16&31==1 or p==14 and w>>16&0x3ff==0x21 or w==0xe8410028
def windows(a):
    T=[(i,tok(w)) for i,w in enumerate(words(a)) if not frame(w)]
    for q in range(len(T)-N+1):
        m={}; k=[]
        for i,(o,rs) in T[q:q+N]: k.append((o,tuple(m.setdefault(r,len(m)) if r not in (1,13) else -r for r in rs)))
        if sum(o[0] in ('b','bc','toc') for o,_ in k)>N//2: continue
        yield hash(tuple(k)),T[q][0],T[q+N-1][0]
def matched(): return sorted({int(f['metadata']['virtualAddress']) for u in json.load(open('progress/report.json'))['units'] for f in u.get('functions',[]) if f.get('fuzzyMatchPercent',0)>=100})
def build():
    D=defaultdict(list)
    for a in matched():
        if a in F:
            for h,i,j in windows(a):
                if len(D[h])<6: D[h].append(a)
    PK.write_bytes(pickle.dumps(dict(D))); return D
def look(a,D):
    cov=set(); C=Counter(); runs=defaultdict(set)
    for h,i,j in windows(a):
        s=[x for x in D.get(h,()) if x!=a]
        if s: cov|=set(range(i,j+1))
        for x in s: C[x]+=1/len(s); runs[x]|=set(range(i,j+1))
    n=sum(not frame(w) for w in words(a)); return sum(not frame(words(a)[i]) for i in cov)/n,C,runs
if __name__=='__main__':
    t=time.time(); D=pickle.loads(PK.read_bytes()) if PK.exists() and '-b' not in sys.argv else build(); print(len(D),'phrases, %.0f s'%(time.time()-t))
    for x in [x for x in sys.argv[1:] if x!='-b']:
        a=int(x,16); c,C,R=look(a,D); print('%08x %4d bytes, %3.0f%% known;'%(a,F[a],100*c),', '.join('%08x (%d words, from %d)'%(y,len(R[y]),min(R[y])) for y,_ in sorted(C.items(),key=lambda z:-len(R[z[0]]))[:4]))
