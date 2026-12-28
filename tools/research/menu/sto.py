# sto.py OUTDIR FILE...: hill climb over the order of runs of plain stores (one statement moved at a time), shared zero variables and value types of the constants
import sys,re,os,random; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
LV=r'\*?\(?[A-Za-z_][^;{}=!<>?,]*?(?:->|\.|\[)[^;{}=!<>?]*?'
ST=r'(?:(?<=[;{}\s])%s=(?!=)[^;{}=]*;)'%LV
RUN=re.compile(r'(?<=[;{}] )(?:%s=(?!=)[^;{}]*?; ?){3,}'%LV)
MAXN=int(os.environ.get('MAXN','3000'))
def runs(s):
    i=s.rfind('extern "C" {\n'); i=max(i,0)
    return [(m.start(),m.end()) for m in RUN.finditer(s,i)]
def split(t): return [x.strip()+';' for x in t.split(';') if x.strip()]
def nb(s):
    R=[]
    for a,b in runs(s):
        L=split(s[a:b]); n=len(L)
        for i in range(n):
            for j in range(n):
                if i==j or j==i-1: continue
                M=L[:]; x=M.pop(i); M.insert(j,x); R.append(s[:a]+' '.join(M)+' '+s[b:])
        # chains and typed zeros
        for i in range(n):
            if re.search(r'= 0;$',L[i]):
                for v in ('0u','(u8)0','0.0f'): 
                    if v=='0.0f': continue
                for v in ('z_',):
                    M=L[:]; M[i]=L[i][:-3]+' '+v+';'
        Z=[i for i in range(n) if re.search(r'= 0;$',L[i])]
        if len(Z)>1 and 'z_' not in s:
            for ty in ('int','u8','u16','u32','u64'):
                M=[re.sub(r'= 0;$','= z_;',x) for x in L]
                R.append(s[:a]+ty+' z_ = 0; '+' '.join(M)+' '+s[b:])
        W={}
        for i in range(n):
            m=re.search(r'= (-?\d+);$',L[i])
            if m: W.setdefault(m[1],[]).append(i)
        for k,I in W.items():
            if len(I)>1 and 'k_' not in s:
                for ty in ('int','u8','u16'):
                    M=[re.sub(r'= %s;$'%re.escape(k),'= k_;',x) for x in L]
                    R.append(s[:a]+ty+' k_ = '+k+'; '+' '.join(M)+' '+s[b:])
    return R
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]
    if z>=9 or z==0 or not runs(s): return None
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
            if not eq or stall>12: break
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
