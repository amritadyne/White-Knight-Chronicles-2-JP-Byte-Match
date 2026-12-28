"""vo.py MAXSCORE [ADDR...]: flag clears/sets written through a volatile access (target: mr r9,rS; lwzu r0,K(r9); rlwinm; stw r0,0(r9)).
Each `P->bit = 0|1;` / `P->w &= ..;` / `|=` / `^=` alone, all together, then greedily. N= workers."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
E=r'(?<![\w>.])((?:\(\([^()]*\*\)[^;(){}]*\)|[A-Za-z_]\w*)(?:(?:->|\.)\w+)*)'
P1=re.compile(E+r'(->|\.)(\w+) (=|&=|\|=|\^=) ([^;{}]{1,40});')
def bits(t):
    S=set()
    for m in re.finditer(r'(\w+) ?: ?\d+(?=[,;])',t): S.add(m[1])
    return S
def var(t):
    i=t.find('#include "wkc2.h"'); B=bits(t); sites=[]
    for m in P1.finditer(t,i):
        if m[4]=='=' and not (m[3] in B): 
            # whole word:  s->f = s->f & ..
            if not re.search(r'->%s\b'%m[3],m[5]): continue
        sites.append(m)
    def ap(ms):
        x=t
        for m in sorted(ms,key=lambda m:-m.start()):
            b=m[1]; o=m[2]
            if o=='->': r='((volatile __typeof__(*(%s))*)(%s))->%s %s %s;'%(b,b,m[3],m[4],m[5])
            else: r='((volatile __typeof__(%s)*)&(%s))->%s %s %s;'%(b,b,m[3],m[4],m[5])
            x=x[:m.start()]+r+x[m.end():]
        return x
    out=[]
    if len(sites)>1: out.append(ap(sites))
    by={}
    for m in sites: by.setdefault((m[1],m[4],m[5]),[]).append(m)
    if len(by)>1: out+= [ap(v) for v in by.values()]
    z=[m for m in sites if m[5].strip()=='0' or m[4]=='&=']
    if 0<len(z)<len(sites): out.append(ap(z))
    out+= [ap([m]) for m in sites]
    return out[:40]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(6):
        n=b
        for x in var(best):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); J=[]
    W=sys.argv[2:]
    for a in W:
        c=[p for p in ('build/heron/uk/%s.cpp'%a,'build/heron/uh/%s.cpp'%a) if os.path.exists(p)]
        if c and not os.path.exists('build/try/ti/done/%s.cpp'%a): J.append((a,min(c,key=lambda p:sc(open(p).read()))))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('done')
