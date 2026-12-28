"""un.py MAXSCORE [ADDR...]: scalar members wrapped in a union (`union { u32 k; char k_[4]; }`): an access through a union aliases
everything, so loads don't move past the store (0076a8d0). Each member alone, then greedily more. N= workers, LO= lower bound."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
SZ={'u8':1,'s8':1,'bool':1,'u16':2,'s16':2,'u32':4,'int':4,'s32':4,'float':4,'FLT':4,'u64':8,'s64':8,'long':8}
MB=re.compile(r'(?<=[;{] )(u8|s8|bool|u16|s16|u32|int|s32|float|FLT|u64|s64|long|(?:const )?\w+\*+) (\w+(?:, \**\w+)*);')
def fields(t):
    r=[]
    for m in re.finditer(r'\bstruct \w+[^;{(]*\{',t):
        d=0
        for j in range(m.end()-1,len(t)):
            d+=(t[j]=='{')-(t[j]=='}')
            if d==0: break
        for x in MB.finditer(t,m.end()-1,j):
            k=t[m.end():x.start()]
            if k.count('{')!=k.count('}') or 'union' in k[-12:]: continue
            for f in x[2].split(', '):
                if '*' not in f and re.search(r'(\.|->)%s\b'%f,t[j:]): r.append((x.start(),x.end(),x[1],x[2],f))
    return r
def wrap(t,F):
    a,b,T,L,f=F; P=L.split(', '); j=P.index(f); D=''
    if P[:j]: D+=T+' '+', '.join(P[:j])+'; '
    D+='union { %s %s; char %s__[%d]; }; '%(T,f,f,SZ.get(T,4))
    if P[j+1:]: D+=T+' '+', '.join(P[j+1:])+'; '
    return t[:a]+D.strip()+t[b:]
def one(a):
    p='build/heron/uk/%s.cpp'%a; t=open(p).read(); b0=b=sc(t)
    if b==0 or b>mx or b<lo: return a,b0,b0
    while b>0:
        L=fields(t)
        if len(L)>40: break
        c=min(((sc(wrap(t,F)),i) for i,F in enumerate(L)),default=(9,0))
        if c[0]<b-1e-6: b=c[0]; t=wrap(t,L[c[1]])
        else: break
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
