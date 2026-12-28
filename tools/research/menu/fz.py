"""fz.py OUTDIR LIST: fields (or lifted stores) set to zero as floats: GCC writes a float
zero from its own integer register, so the target has two `li rN,0` in one block.
Tries all, then greedily each, for fields assigned 0 in a near miss."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
TY=r'(?:u32|int|s32|unsigned int|unsigned|void\*|char\*)'
def cast(s): return [m.span() for m in re.finditer(r'\*\((u32|int|s32|unsigned int)\*\)(?=[^;=]*= *(?:0|\(int\)\(0\)|\(u32\)\(0\)) *;)',s)]
def split_decl(s):
    # `u32 a, b;` -> `u32 a; u32 b;` inside structs only
    def f(m):
        ns=[x.strip() for x in m.group(2).split(',')]
        if any(not re.fullmatch(r'\w+',n) for n in ns): return m.group(0)
        return ' '.join('%s %s;'%(m.group(1),n) for n in ns)
    out='';p=0
    for m in re.finditer(r'\bstruct \w+[^;{(]*\{',s):
        if m.start()<p: continue
        d=0
        for j in range(m.end()-1,len(s)):
            if s[j]=='{': d+=1
            elif s[j]=='}':
                d-=1
                if d==0: break
        out+=s[p:m.end()]+re.sub(r'\b(u32|int|s32) (\w+(?:, *\w+)+);',f,s[m.end():j]); p=j
    return out+s[p:]
def one(a):
    p=None
    for d in ('uh','uk'):
        q='build/heron/%s/%s.cpp'%(d,a)
        if os.path.exists(q): p=q; break
    if not p: return a,None,None,''
    s=open(p).read(); b=b0=sc(s)
    if b>=9: return a,b,b,''
    k=s.find('// game'); k=max(k,0)
    n=s[:k]+split_decl(s[k:]); 
    if n!=s and sc(n)==b: s=n
    F=set(re.findall(r'(?:->|\.|[\s;{(,])(\w+) = (?:0|\(int\)\(0\)) *[;)]',s))|set(re.findall(r'[:,] ?(\w+)\(0\)',s))
    fs=[f for f in F if re.search(r'\b(?:u32|int|s32) %s;'%re.escape(f),s[k:])]
    def ap(t,xs):
        for f in xs: t=re.sub(r'\b(?:u32|int|s32) %s;'%re.escape(f),'float %s;'%f,t)
        return t
    best=s; done=[]
    def tr(t,n):
        nonlocal b,best
        z=sc(t)
        if z<b-1e-6: b=z; best=t; done.append(n); return True
    if len(fs)>1: tr(ap(s,fs),'all')
    if b>0:
        for f in fs[:14]:
            if tr(ap(best,[f]),f) and b==0: break
        else:
            if done==['all']:
                for f in fs[:14]:
                    t=re.sub(r'\bfloat %s;'%re.escape(f),'u32 %s;'%f,best)
                    if tr(t,'-'+f) and b==0: break
    c=cast(best)
    if c and b>0:
        t=best
        for x,y in reversed(c): t=t[:x]+'*(float*)'+t[y:]
        tr(t,'casts')
        for i in range(min(len(c),12)):
            c2=cast(best)
            if i<len(c2):
                x,y=c2[len(c2)-1-i] if i<len(c2) else c2[0]
                tr(best[:x]+'*(float*)'+best[y:],'c%d'%i)
            if b==0: break
    if b<b0:
        os.makedirs(OUT,exist_ok=True); open(OUT+'/'+a+'.cpp','w').write(best)
        if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
        elif p.startswith('build/heron/uh'): open(p,'w').write(best)
        else: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    return a,b0,b,' '.join(done)
def two(a):
    p=None
    for d in ('uh','uk'):
        q='build/heron/%s/%s.cpp'%(d,a)
        if os.path.exists(q): p=q; break
    if not p: return a,None,None,''
    s=open(p).read(); b=b0=sc(s)
    if b>=9 or b==0: return a,b,b,''
    k=max(s.find('// game'),0)
    def sd(m):
        ns=[x.strip() for x in m.group(2).split(',')]
        return ' '.join('%s %s;'%(m.group(1),n) for n in ns)
    n=s[:k]+re.sub(r'\b(u8|char|s8|bool|FLT) (\w+(?:, *\w+)+);',sd,s[k:])
    if n!=s and sc(n)==b: s=n
    F=set(re.findall(r'(?:->|\.|[\s;{(,])(\w+) = (?:0|1|\(u8\)\([01]\)|\(int\)\(0\)) *[;)]',s))|set(re.findall(r'[:,] ?(\w+)\([01]\)',s))
    T8=r'\b(u8|char|s8|bool|FLT|signed char) %s;'
    fs=[f for f in F if re.search(T8%re.escape(f),s[k:])]
    def ap(t,xs,ty):
        for f in xs: t=re.sub(T8%re.escape(f),ty+' %s;'%f,t)
        return t
    best=s; done=[]
    def tr(t,n):
        nonlocal b,best
        z=sc(t)
        if z<b-1e-6: b=z; best=t; done.append(n); return True
    if len(fs)>1:
        for ty in ('bool','u8'): tr(ap(s,fs,ty),'all'+ty)
    for f in fs[:14]:
        for ty in ('bool','u8'):
            if b>0: tr(ap(best,[f],ty),f+ty)
    if b<b0:
        os.makedirs(OUT,exist_ok=True); open(OUT+'/'+a+'.cpp','w').write(best)
        if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
        open(p,'w').write(best)
    return a,b0,b,' '.join(done)
if __name__=='__main__':
    OUT=sys.argv[1]; L=open(sys.argv[2]).read().split()
    with Pool(int(os.environ.get('N','3'))) as P:
        for r in P.imap_unordered(two if os.environ.get('MODE')=='bool' else one,L):
            if r[1] is None: continue
            print(*r,'EXACT' if r[2]==0 else ('better' if r[2]<r[1] else ''),flush=True)
