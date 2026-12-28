# mov.py OUTDIR FILE...: hill climb: any simple statement (stores, declarations, calls) of one block moved to another place in the same block; operand swaps of + | & == !=; initialisers split from declarations
import sys,re,os,random; sys.path.insert(0,'tools/research/menu'); import vary,sto
from concurrent.futures import ThreadPoolExecutor
MAXN=int(os.environ.get('MAXN','1500'))
SIMPLE=re.compile(r'(?:[^;{}()]|\((?:[^;{}()]|\((?:[^;{}()]|\([^;{}()]*\))*\))*\))+;')
KW=re.compile(r'^(?:if|for|while|do|else|return|switch|case|default|break|continue|goto|struct|union|typedef|enum|extern)\b|^\w+:')
def seqs(s):
    i=max(s.rfind('extern "C" {\n'),0); i=s.find('{',i+12) if i else 0
    R=[]; cur=[]; p=i+1
    while p<len(s):
        while p<len(s) and s[p] in ' \n\t': p+=1
        m=SIMPLE.match(s,p)
        if m and not KW.match(m[0]): cur.append((p,m.end())); p=m.end(); continue
        if len(cur)>1: R.append(cur)
        cur=[]
        # advance to the next boundary
        q=re.compile(r'[;{}]').search(s,p)
        if not q: break
        p=q.end()
    if len(cur)>1: R.append(cur)
    return R
OP=r'((?:\w+(?:->|\.)?)+(?:\[[^\[\]]*\])?)'
def nb(s):
    R=[]
    for c in seqs(s):
        a,b=c[0][0],c[-1][1]; L=[s[x:y] for x,y in c]; n=len(L)
        for i in range(n):
            for j in range(n):
                if i==j or j==i-1: continue
                M=L[:]; x=M.pop(i); M.insert(j,x); R.append(s[:a]+' '.join(M)+s[b:])
    i=max(s.rfind('extern "C" {\n'),0); B=s[i:]
    for op in ('+','|','&','==','!=','*'):
        for m in re.finditer(r'(?<![\w.>\])*&] )(?<![\w.>\])*&])'+OP+' '+re.escape(op)+' '+OP+r'(?![\w.(\[]|->| [*/%])',B):
            R.append(s[:i]+B[:m.start()]+m[2]+' '+op+' '+m[1]+B[m.end():])
    return R
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]
    if z>=9 or z==0: return None
    n=0; seen={s}; rnd=random.Random(int(a,16)); stall=0
    while n<MAXN and z>0:
        C=[t for t in nb(s) if t not in seen]; rnd.shuffle(C)
        if not C: break
        best=None; eq=[]
        for t in C:
            seen.add(t); n+=1; q=vary.score(t)[0]
            if q<z: best=(q,t); break
            if q==z: eq.append(t)
            if n>=MAXN: break
        if best: z,s=best; stall=0
        else:
            stall+=1
            if not eq or stall>6: break
            s=rnd.choice(eq)
    if z<z0:
        o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(s)
    return a,z0,z,n
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    if r: print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
