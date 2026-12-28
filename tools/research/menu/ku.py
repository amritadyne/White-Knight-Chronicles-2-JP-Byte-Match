"""ku.py MAXSCORE [ADDR...]: loads a call's argument (a global's member, or p->member) into a u64 temporary 0 to 3 statements earlier:
the zero extension is then already done, so the load moves without a clrldi (007bc0b4). N= workers, LO= lower bound."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
AR=re.compile(r'(?<=[(,] )(g_[0-9a-f]{8}(?:\.\w+|->\w+)?|(?<!&)\b[a-z]\w*->\w+(?:\.\w+)?)(?=[,)])|(?<=\()(g_[0-9a-f]{8}(?:\.\w+|->\w+)?|[a-z]\w*->\w+(?:\.\w+)?)(?=[,)])')
def starts(t,i,lo):
    """statement starts at and before i, inside the same block"""
    r=[];d=0;j=i-1
    while j>lo and len(r)<4:
        ch=t[j]
        if ch==')': d+=1
        elif ch=='(':
            d-=1
        elif ch=='}': break
        elif ch in ';{' and d<=0:
            if t[j+1:j+2] and not re.match(r'\s*(else|case)\b',t[j+1:]): r.append(j+1)
            if ch=='{': break
            d=0
        j-=1
    return r
def cands(t):
    b=t.rfind('extern "C"'); b=t.find('{',b)
    for m in AR.finditer(t,b):
        e=m[1] or m[2]; k=m.start()
        L=re.sub(r'\W','',e)[:12]
        for p in starts(t,k,b):
            if re.match(r'\s*(if|for|while|do|switch|return)\b',t[p:k]) and p==min(starts(t,k,b)) and 0: continue
            for ty in ('u64','u32'):
                n='kk%d'%k; yield t[:p]+' %s %s = %s;'%(ty,n,e)+t[p:k]+n+t[k+len(e):]
def one(a):
    p='build/heron/uk/%s.cpp'%a; t=open(p).read(); b0=b=sc(t)
    if b==0 or b>mx or b<lo: return a,b0,b0
    for _ in range(4):
        L=list(cands(t))[:260]
        best=(b,None)
        for x in L:
            q=sc(x)
            if q<best[0]-1e-6: best=(q,x)
            if q==0: break
        if best[1] is None: break
        b,t=best
        if b==0: break
    if b<b0-1e-6:
        open(p,'w').write(t)
        if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(t)
    return a,b0,b
mx=float(sys.argv[1]); lo=float(os.environ.get('LO','0'))
if __name__=='__main__':
    W=sys.argv[2:] or [f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp')]
    W=[a for a in W if not os.path.exists('build/try/ti/done/%s.cpp'%a) and os.path.exists('build/heron/uk/%s.cpp'%a)]
    print(len(W),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,W):
            if y<x: print('+' if y else 'EXACT',a,round(x,3),'->',round(y,3),flush=True)
    print('ALLDONE')
