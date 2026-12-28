# sig.py OUTDIR LIST LIM: signatures of the called functions: return type (void/int/u32/bool/... - a callee that returns a value gets its first argument
# moved last), parameter types, one argument more or less; greedy, up to 3 rounds
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
NM=r'(?:fn|stub)_[0-9a-f]{8}'
PR=re.compile(r'(?<![\w*])((?:const )?(?:unsigned |signed |struct )?\w+(?: ?\*+)?) ?\b(%s)\(([^()]*)\);'%NM)
ST=re.compile(r'static ((?:const )?\w+(?: ?\*+)?) ?__attribute__\(\(noinline\)\) (%s)\(([^()]*)\) \{([^{}]*)\}'%NM)
RT=('void','int','u32','void*','bool','u8','u16','short','s64','u64')
PT=('int','u32','void*','u16','short','u8','bool','s64','u64','signed char')
def close(s,i):
    d=0
    for p in range(i,len(s)):
        if s[p]=='(': d+=1
        elif s[p]==')':
            d-=1
            if not d: return p
def params(t): return [x.strip() for x in t.split(',') if x.strip() and x.strip()!='void']
def ty(p): 
    m=re.match(r'(.*?[\w*])\s*(\bp\d+)?$',p); return m[1].strip() if m else p
def stub(ret,nm,P):
    P=[ty(p) for p in P]; c=lambda t:'v' if 'vec' in t else 'f' if t in ('float','double') else 'r'
    I=', '.join('"%s"(p%d)'%(c(t),i) for i,t in enumerate(P)); A=', '.join('%s p%d'%(t,i) for i,t in enumerate(P))
    if ret=='void': return 'static void __attribute__((noinline)) %s(%s) { __asm__ volatile ("" : : %s); }'%(nm,A,I)
    return 'static %s __attribute__((noinline)) %s(%s) { %s r; __asm__ volatile ("" : "=%s"(r) : %s); return r; }'%(ret,nm,A,ret,c(ret),I)
def decls(s):
    for m in ST.finditer(s):
        if '__asm__' in m[4]: yield 's',m
    for m in PR.finditer(s):
        if m[1].split()[0] in ('return','else','goto'): continue
        yield 'p',m
def calls(s,nm,skip):
    R=[]
    for m in re.finditer(r'\b%s\('%nm,s):
        if skip[0]<=m.start()<skip[1]: continue
        R.append((m.end(),close(s,m.end()-1)))
    return R
def tops(x):
    R=[]; d=0; c=''
    for ch in x:
        if ch in '([{': d+=1
        if ch in ')]}': d-=1
        if ch==',' and not d: R.append(c); c=''
        else: c+=ch
    return R+[c] if c.strip() else R
def nb(s):
    for k,m in list(decls(s)):
        P=params(m[3]); 
        if '...' in m[3]: continue
        def mk(r,Q): return stub(r,m[2],Q) if k=='s' else '%s %s(%s);'%(r,m[2],', '.join(Q))
        def put(t,r,Q): return t[:m.start()]+mk(r,Q)+t[m.end():]
        for r in RT:
            if r!=m[1] and not (m[1] in ('float','double')): yield put(s,r,P)
        for i,p in enumerate(P):
            t=ty(p)
            if t in ('float','double') or 'vec' in t or '&' in t: continue
            for q in PT:
                if q!=t:
                    Q=[ty(x) for x in P]; Q[i]=q; yield put(s,m[1],Q)
        C=calls(s,m[2],(m.start(),m.end()))
        if not C or any(c[1] is None for c in C) or len(C)>6: continue
        def withargs(f):
            t=s
            for a,b in reversed(C):
                x=f(tops(t[a:b]))
                t=t[:a]+', '.join(x)+t[b:]
            return t
        n=len(P); off=lambda t: t
        if all(len(tops(s[a:b]))==n for a,b in C):
            V=['0','1','-1']
            for x in sorted({y.strip() for a,b in C for y in tops(s[a:b])}|set(re.findall(r'@A\(([^)]*)\)',s)[0].replace('*',' ').split() if 0 else [])):
                if len(x)<40: V.append(x)
            sg=re.search(r'fn_@A\(([^)]*)\)',s)
            if sg: V+=[w for w in re.findall(r'(\w+)\s*(?:,|$)',sg[1])]
            for v in dict.fromkeys(V):
                if n>=8: break
                t=withargs(lambda L:[z.strip() for z in L]+[v]); mm=[x for kk,x in decls(t) if x[2]==m[2] and kk==k]
                if mm: 
                    q=mm[0]; ptr='*' in v or '&' in v
                    for typ in (('int',) if v.lstrip('-').isdigit() else ('u32','void*')): yield t[:q.start()]+mk(m[1],[ty(x) for x in P]+[typ])+t[q.end():]
            if n:
                t=withargs(lambda L:[z.strip() for z in L[:-1]]); mm=[x for kk,x in decls(t) if x[2]==m[2] and kk==k]
                if mm: q=mm[0]; yield t[:q.start()]+mk(m[1],[ty(x) for x in P[:-1]])+t[q.end():]
def run(x):
    z0,f=x; s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; best=(z0,s); n=0
    for r in range(3):
        b=best; seen=set()
        for t in nb(b[1]):
            if t in seen: continue
            seen.add(t); n+=1
            try: z=vary.score(t)[0]
            except Exception: z=9
            if z<best[0]-1e-9: best=(z,t)
            if z==0: break
        if best is b or best[0]==0: break
    if best[0]<z0:
        o=sys.argv[1]; os.makedirs(o,exist_ok=True); open('%s/%s.cpp'%(o,a),'w').write(best[1])
        if best[0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best[1])
        print(a,z0,best[0],n,flush=True)
if __name__=='__main__':
    L=[l.split() for l in open(sys.argv[2])]; L=[(float(a),b) for a,b in L if float(a)<=float(sys.argv[3])]
    L=[x for x in L if not os.path.exists('build/try/ti/done/'+os.path.basename(x[1]))]
    def g(x):
        try: run(x)
        except Exception as e: print(x[1],repr(e)[:100],flush=True)
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,L))
    print('END')
