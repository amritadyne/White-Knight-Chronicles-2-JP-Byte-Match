"""zt.py OUTDIR LIST: GCC predicts a pointer test (`if (p)`) as taken and an integer
one as even, which moves the arms of an if/else and changes the branch hints.
Tries both readings at every zero test of a near miss, greedily."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
T=re.compile(r'\b(if|while) \(')
def par(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='(': d+=1
        elif s[j]==')':
            d-=1
            if d==0: return j
    return -1
def split(e):
    # top-level && / || operands with their spans
    out=[]; d=0; st=0; i=0
    while i<len(e):
        c=e[i]
        if c in '([{': d+=1
        elif c in ')]}': d-=1
        elif d==0 and e[i:i+2] in ('&&','||'): out.append((st,i)); i+=2; st=i; continue
        i+=1
    out.append((st,len(e))); return out
def sites(s,k):
    R=[]
    for m in T.finditer(s,k):
        i=m.end()-1; j=par(s,i)
        if j<0: continue
        e=s[i+1:j]
        for a,b in split(e):
            x=e[a:b]; y=x.strip()
            if not y or re.search(r'[^=!<>]=[^=]|\+\+|--|[<>]',y.replace('->','.')): continue
            m2=re.fullmatch(r'(.*\S)\s*(==|!=)\s*(?:0|\(int\)\(0\)|NULL)',y,re.S)
            if m2: v,op=m2.group(1),m2.group(2)
            elif re.search(r'==|!=',y): continue
            elif y[0]=='!': v,op=y[1:].strip(),'=='
            else: v,op=y,'!='
            R.append((i+1+a,i+1+b,v,op))
    return R
def forms(v,op):
    return ['(int)(%s) %s 0'%(v,op),'(void*)(%s) %s 0'%(v,op),'zi_@A((u32)(%s)) %s 0'%(v,op),'zp_@A((u32)(%s)) %s 0'%(v,op)]
H='static inline u32 zi_@A(u32 v) { return v; } static inline void* zp_@A(u32 v) { return (void*)v; } '
def w(f):
    try:
        s=vary.resolve(open(f).read()); z=z0=vary.score(s)[0]
        if z>=float(os.environ.get('MX','0.5')) or z==0: return
        a=os.path.basename(f)[:8]
        if os.path.exists('build/try/ti/done/%s.cpp'%a): return
        i=s.index('\n',s.index('#include')); 
        k=[m.start() for m in re.finditer(r'fn_@A\(',s)]
        if not k: return
        m=re.search(r'(extern "C" )?static|struct|extern|template|typedef|union|class|inline|int |void |u32 |bool ',s[i:]); p=i+m.start()
        n=len(sites(s,k[-1]))
        if n>14: return
        imp=True; rounds=0; n0=n
        while imp and rounds<4 and z>0:
            imp=False; rounds+=1
            for q in range(n0):
                k1=[m.start() for m in re.finditer(r'fn_@A\(',s)][-1]
                S=sites(s,k1)
                if q>=len(S): break
                a0,b0,v,op=S[q]
                best=None
                if v.startswith('zi_') or v.startswith('zp_') : continue
                for g in forms(v,op):
                    t=s[:a0]+g+s[b0:]
                    if 'zi_@A(' in g or 'zp_@A(' in g:
                        if 'inline u32 zi_@A' not in t: t=t[:p]+H+t[p:]
                    y=vary.score(t)[0]
                    if y<z-1e-9 and (best is None or y<best[0]): best=(y,t)
                    if y==0: break
                if best: z,s=best; imp=True
                if z==0: break
        if z<z0:
            open('build/try/ti/done/%s.cpp'%a if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,2):
            if r: print(*r,flush=True)
