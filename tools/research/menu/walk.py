# walk.py OUTDIR LIST LIM: novelty search. All rewrites of all tools (greedy forms, statement moves, operand swaps, callee signatures, flags); every candidate whose
# OBJECT CODE is new goes into a queue ordered by score, also when it is no better: many last differences need two or three neutral steps
import sys,re,os,random,heapq; sys.path.insert(0,'tools/research/menu'); import vary,fast,greedy,mov,sig,zlib
from concurrent.futures import ThreadPoolExecutor
MAXN=int(os.environ.get('MAXN','1500')); K=int(os.environ.get('K','120')); SL=float(os.environ.get('SLACK','.05'))
F='-fno-strict-aliasing -fno-tree-ter -fno-tree-dominator-opts -fno-ivopts -fno-schedule-insns -fno-reorder-blocks -fno-tree-ch -fno-tree-copyrename -fno-tree-pre -fno-gcse -fexceptions -fno-crossjumping -fno-regmove -fno-tree-vrp -fno-cse-skip-blocks -fno-expensive-optimizations -fno-tree-dce -fno-tree-copy-prop -fno-guess-branch-probability'.split()
OPS=re.compile(r' (<|>|<=|>=|==|!=|\+|&|\|) ')
def lft(s,p):
    q=p; d=0
    while q>0:
        c=s[q-1]
        if c in ')]': d+=1
        elif c in '([':
            if not d: break
            d-=1
        elif not d and not (c.isalnum() or c in '_.>-*&!'): break
        elif not d and c in '-' and s[q]!='>': break
        q-=1
        if p-q>90: return None
    return q
def rgt(s,p):
    q=p; d=0
    while q<len(s):
        c=s[q]
        if c in '([': d+=1
        elif c in ')]':
            if not d: break
            d-=1
        elif not d and not (c.isalnum() or c in '_.>-*&!'): break
        q+=1
        if q-p>90: return None
    return q
FLIP={'<':'>','>':'<','<=':'>=','>=':'<='}
def extra(s):
    i=max(s.rfind('extern "C" {\n'),0); B=s[i:]
    for m in OPS.finditer(B):
        l,r=lft(B,m.start()),rgt(B,m.end())
        if l is None or r is None or l==m.start() or r==m.end(): continue
        yield s[:i]+B[:l]+'%s %s %s'%(B[m.end():r],FLIP.get(m[1],m[1]),B[l:m.start()])+B[r:]
    for m in re.finditer(r'(?<![\w.>])((?:\w+(?:->|\.))*\w+) ([+|&-])= ([^;=]{1,90});',B): yield s[:i]+B[:m.start()]+'%s = %s %s (%s);'%(m[1],m[1],m[2],m[3])+B[m.end():]
    for m in re.finditer(r'\bif \((!?)(\w[\w>.-]*)\) (?=\{|\w)',B): yield s[:i]+B[:m.start()]+'if (%s %s 0) '%(m[2],'==' if m[1] else '!=')+B[m.end():]
    for m in re.finditer(r'\b(int|u32|s64|u64|short|u16|u8|bool|s16|char) (\w+)(?= ?[;=])',B):
        for t in ('int','u32','s64','u64','u16','u8','short','bool'):
            if t!=m[1]: yield s[:i]+B[:m.start()]+t+' '+m[2]+B[m.end():]
    m=re.search(r'// flags: (.*)',s); cur=m[1].split()
    for g in F: yield s[:m.start(1)]+' '.join([c for c in cur if c!=g] if g in cur else cur+[g])+s[m.end(1):]
KW=mov.KW
def seqs(s):
    m=re.search(r'\bfn_@A\([^)]*\)[^{;]*\{',s)
    if not m: return []
    R=[]; cur=[]; d=0; st=m.end(); i=st
    while i<len(s):
        c=s[i]
        if c in '([': d+=1
        elif c in ')]': d-=1
        elif c==';' and d==0:
            q=st
            while s[q] in ' \n\t': q+=1
            t=s[q:i+1]
            if KW.match(t) or not t[:-1].strip():
                if len(cur)>1: R.append(cur)
                cur=[]
            else: cur.append((q,i+1))
            st=i+1
        elif c in '{}':
            if len(cur)>1: R.append(cur)
            cur=[]; st=i+1
        i+=1
    if len(cur)>1: R.append(cur)
    return R
def moves(s):
    for c in seqs(s):
        a,b=c[0][0],c[-1][1]; L=[s[x:y] for x,y in c]; n=len(L)
        for i in range(n):
            for j in range(max(0,i-6),min(n,i+7)):
                if i==j or j==i-1: continue
                M=L[:]; x=M.pop(i); M.insert(j,x); yield s[:a]+' '.join(M)+s[b:]
def ev(t):
    r=fast.run(t,'h'); h=r.rsplit('HASH ',1)[-1].strip()
    if re.search(r' 1/1 match',r): return 0.0,h
    m=re.search(r'/([01]\.\d{3})',r)
    return (float(m[1]) if m else 9.0),h
def run(x):
    z0,f=x; s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]
    if os.path.exists('build/try/ti/done/%s.cpp'%a): return
    z,h=ev(s); best=(z,s); seen={h}; txt={hash(s)}; H=[(z,0,0,s)]; n=0; c=0; rnd=random.Random(int(a,16))
    while H and n<MAXN and best[0]>0:
        q,dep,_,b=heapq.heappop(H); C=[]
        for g in (lambda:[t for _,t in greedy.forms(b,a,None,q)],lambda:list(moves(b)),lambda:list(sig.nb(b)),lambda:list(extra(b))):
            try: L=g()
            except Exception: continue
            rnd.shuffle(L); C.append(L[:K])
        C=[t for L in C for t in L]; rnd.shuffle(C)
        for t in C:
            k=hash(t)
            if k in txt: continue
            txt.add(k); n+=1; q2,h=ev(t)
            if q2>=9 or h in seen: continue
            seen.add(h)
            if q2<=best[0]+SL: c+=1; heapq.heappush(H,(q2,dep+1,c,t))
            if q2<best[0]-1e-9:
                best=(q2,t)
                if q2<q-1e-9: break
            if q2==0 or n>=MAXN: break
    if best[0]<z0-1e-9:
        o=sys.argv[1]; os.makedirs(o,exist_ok=True); open('%s/%s.cpp'%(o,a),'w').write(best[1])
        if best[0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best[1])
    print(a,z0,best[0],n,len(seen),flush=True)
if __name__=='__main__':
    L=[l.split() for l in open(sys.argv[2])]; L=[(float(a),b) for a,b in L if float(a)<=float(sys.argv[3])]
    def g(x):
        try: run(x)
        except Exception as e: print(x[1],repr(e)[:100],flush=True)
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,L))
    print('END')
