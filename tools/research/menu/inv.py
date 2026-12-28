"""inv.py MAXSCORE [ADDR...]: order of consecutive assignments, solved from the output instead of searched. Each statement is
matched to its store by leaving it out once; then the statement in every slot is replaced by the one whose store the target
prints at that place, and again until it is stable. N= workers, LO= lower bound."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary,fast
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
ST=re.compile(r'(st\w+) \w+,(-?\d+)\((?!r1\))r\d+\)')
def lst(t):
    o=fast.run(t,True); A=[];B=[]
    for l in o.split('\n')[1:]:
        l=l[6:]; p=l.split('|') if l[:0]=='*' or '|' in l else [l,l]
        for L,x in ((A,p[0]),(B,p[1])):
            m=ST.search(x)
            if m: L.append(m[1].replace('u','')+m[2])
    return A,B
def runs(t):
    i0=t.find('#include "wkc2.h"'); out=[]
    for m in re.finditer(r'(?:(?<=[;{}] )(?!return|for|if|while)[\w>\-.\[\]]*(?:->|\.|\])[\w>\-.\[\]]* = [^;()]*; ?){3,}',t[i0:]):
        out.append((i0+m.start(),i0+m.end()))
    return out
def solve(t,b):
    best=t; bb=b
    for a,e in runs(t):
        L=re.findall(r'[^;]*; ?',t[a:e]); L=[x.strip() for x in L if x.strip()]
        if len(L)>45: continue
        t0,o0=lst(t)
        if not o0: continue
        km={}
        for i in range(len(L)):
            _,o=lst(t[:a]+' '.join(L[:i]+L[i+1:])+' '+t[e:])
            if not o: continue
            d=[k for k in set(o0) if o0.count(k)>o.count(k)]
            if len(d)==1 and o0.count(d[0])==1 and t0.count(d[0])==1 and d[0] not in km.values(): km[i]=d[0]
        if len(km)<2: continue
        slots=sorted(km); ks=set(km.values()); T=[k for k in t0 if k in ks]; st={km[i]:L[i] for i in km}; cur=[km[i] for i in slots]; seen=set()
        for it in range(8):
            if tuple(cur) in seen: break
            seen.add(tuple(cur)); M=list(L)
            for i,k in zip(slots,cur): M[i]=st[k]
            x=t[:a]+' '.join(M)+' '+t[e:]; z=sc(x)
            if z<bb-1e-6: bb=z; best=x
            if z==0: return best,0
            _,o=lst(x); o=[k for k in o if k in ks]
            if sorted(o)!=sorted(T) or o==T: break
            cur=[T[o.index(k)] for k in cur]
    return best,bb
def one(J):
    a,p=J; t=open(p).read().replace('@A',J[0]); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(2):
        try: x,n=solve(best,b)
        except Exception as ex: break
        if n<b: best,b=x,n
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split(); p='build/heron/uk/%s.cpp'%f[1]
        if float(os.environ.get('LO','0'))<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]): J.append((f[1],p if os.path.exists(p) else f[3]))
    for w in W:
        if w not in [j[0] for j in J] and os.path.exists('build/heron/uk/%s.cpp'%w): J.append((w,'build/heron/uk/%s.cpp'%w))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
