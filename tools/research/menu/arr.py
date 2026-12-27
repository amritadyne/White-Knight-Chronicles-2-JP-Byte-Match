# arr.py OUT FILE...: FIELD(T, base + index*stride + const, N) as an element of a member array
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
from loops import bal
from concurrent.futures import ThreadPoolExecutor
T='template<class T, int S, int O> struct AR { char z[O]; struct E { T f; char y[S - sizeof(T)]; } e[1024]; };\n#define ARR(T, S, O, p, i) (((AR<T, S, O>*)(p))->e[i].f)\n'
SZ={'u8':1,'s8':1,'char':1,'bool':1,'u16':2,'s16':2,'short':2,'u32':4,'int':4,'float':4,'u64':8,'double':8}
def split(x,ops):
    """top level split of x at ' op '"""
    d=0;R=[];p=0;i=0
    while i<len(x):
        c=x[i]
        if c in '([': d+=1
        elif c in ')]': d-=1
        elif d==0 and c==' ' and x[i:i+3] in ops and x[i+1] in '+-*<':
            pass
        if d==0 and c in ' ,':
            for o in ops:
                if x.startswith(o,i): R.append(x[p:i]); R.append(o.strip()); i+=len(o)-1; p=i+1; break
        i+=1
    R.append(x[p:]); return R
def strip(x):
    x=x.strip()
    while True:
        m=re.match(r'\((?:char\*|void\*)\)',x)
        if m: x=x[m.end():]; continue
        if x.startswith('(') and bal(x,0)==len(x)-1: x=x[1:-1].strip(); continue
        return x
def terms(x):
    """[(kind, text, stride)]"""
    x=strip(x); S=split(x,(' + ',' - '))
    if len(S)>1:
        R=[]; sg=1
        for k,y in enumerate(S):
            if k%2: sg=1 if y=='+' else -1; continue
            for t in terms(y):
                if sg<0:
                    if t[0]!='c': raise ValueError
                    t=('c',-t[1],0)
                R.append(t)
        return R
    if re.fullmatch(r'-?\d+',x): return [('c',int(x),0)]
    S=split(x,(' << ',' * ',' & ',' | ',' ^ ',' >> ',' / ',' ? ',' : ',' == '))
    if len(S)==3 and S[1]=='<<' and S[2].isdigit(): return [('i',S[0],1<<int(S[2]))]
    if len(S)==3 and S[1]=='*' and S[2].isdigit(): return [('i',S[0],int(S[2]))]
    if len(S)>1: raise ValueError
    return [('b',x,0)]
def one(b,m):
    e=bal(b,m.end()-1); a=b[m.end():e]; P=split(a,(', ',))
    P=[p for p in P if p!=',']
    if len(P)!=3 or not P[2].isdigit() or P[0] not in SZ: return None
    try: Q=terms(P[1])
    except ValueError: return None
    B=[q for q in Q if q[0]=='b']; I=[q for q in Q if q[0]=='i']; C=sum(q[1] for q in Q if q[0]=='c')+int(P[2])
    if len(B)!=1 or len(I)!=1 or C<0: return None
    S=I[0][2]; z=SZ[P[0]]
    if S<z or S%z or C%z: return None
    if B[0][1].startswith(('fn_','stub_')): return None
    return e,'ARR(%s, %d, %d, %s, %s)'%(P[0],S,C,B[0][1],strip(I[0][1]))
def arr(s,only=None):
    h=re.search(r'(?m)^(extern "C" )?\w+\*? fn_(@A|\w{8})\((?=[^;]*\{)',s[s.index('//BODY'):]); k=s.index('//BODY')+h.start(); a,b=s[:k],s[k:]; n=0
    M=list(re.finditer(r'\bFIELD\(',b))
    for m in reversed(M):          # inner ones first: they come later in the text
        r=one(b,m)
        if r and (only is None or only(r[1])): b=b[:m.start()]+r[1]+b[r[0]+1:]; n+=1
    if not n: return s,0
    u=a.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1
    return a[:u]+('' if 'struct AR ' in a else T)+a[u:]+b,n
def forms(s):
    t,n=arr(s); R=[]
    if n:
        R.append(('arr',t))
        for nm,f in (('arr_s',lambda r:re.search(r', s, ',r)),('arr_g',lambda r:'g_' in r)):
            t2,k=arr(s,f)
            if 0<k<n: R.append((nm,t2))
        import fld
        t3,k=fld.fld(t)
        if k: R.append(('arr+fld',t3))
    return R
def g(f):
    try:
        s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; F=forms(s)
        if not F: return
        z0=vary.score(s)[0]; z,n,t=min(((vary.score(t)[0],n,t) for n,t in F),key=lambda q:q[0]); print(a,z0,z,n,t.count('ARR(')-1,flush=True)
        if z<z0:
            o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(t)
    except Exception as e: print(f,repr(e)[:80],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
