"""ms.py MAXSCORE [ADDR...]: zero stores to neighbouring fields, and loops that clear an array, as __builtin_memset (sign: `addi rN,rM,K` and a run
of `stw r0,k(rN)` through it, sth for a run of shorts). Also single fields. N= workers."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
LV=r'[\w@]+(?:(?:->|\.)\w+|\[\w+\])+'
Z=r'(?:(?:%s) = (?:0|0\.0f|false|NULL);\s*)'%LV
RUN=re.compile(Z+'+')
FOR=re.compile(r'for \((?:int|u32|s32|u16|u8|char) (\w+) = 0; \1 (?:<|!=) (\w+); (?:\1\+\+|\+\+\1)\) \{?\s*(%s)\[\1\] = (?:0|0\.0f|false);\s*\}?'%LV)
def var(t):
    out=[]; b0=max(t.find('extern "C"'),0)
    for m in FOR.finditer(t):
        out.append(t[:m.start()]+'__builtin_memset(%s, 0, %s * sizeof(%s[0])); '%(m[3],m[2],m[3])+t[m.end():])
    for m in RUN.finditer(t,b0):
        L=[x.strip() for x in re.findall(Z,m[0])]
        if len(L)>30: continue
        F=[re.match(LV,x)[0] for x in L]
        for i in range(len(L)):
            for j in range(i,len(L)):
                e='__builtin_memset(&%s, 0, sizeof(%s));'%(F[i],F[i]) if i==j else '__builtin_memset(&%s, 0, (char*)(&%s + 1) - (char*)&%s);'%(F[i],F[j],F[i])
                out.append(t[:m.start()]+' '.join(L[:i]+[e]+L[j+1:])+' '+t[m.end():])
    # methods and constructors that clear their own members
    for m in re.finditer(r'\{((?:\s*\w+(?:\[\d+\])? = (?:0|0\.0f|false);)+)\s*\}',t):
        L=[x.strip() for x in re.findall(r'\s*(\w+(?:\[\d+\])?) = [^;]*;',m[1])]
        out.append(t[:m.start()]+'{ __builtin_memset(this, 0, sizeof(*this)); }'+t[m.end():])
        for i in range(len(L)):
            for j in range(i,len(L)):
                e='__builtin_memset(&%s, 0, (char*)(&%s + 1) - (char*)&%s);'%(L[i],L[j],L[i])
                out.append(t[:m.start()]+'{ '+' '.join([x+' = 0;' for x in L[:i]]+[e]+[x+' = 0;' for x in L[j+1:]])+' }'+t[m.end():])
    for m in re.finditer(r'for \(\w+ (\w+) = 0; \1 (?:<|!=) (\w+); (?:\1\+\+|\+\+\1)\) \{?\s*(\w+)\[\1\] = (?:0|0\.0f|false);\s*\}?',t):
        out.append(t[:m.start()]+'__builtin_memset(%s, 0, %s * sizeof(%s[0])); '%(m[3],m[2],m[3])+t[m.end():])
    # zero vectors set through a method with arguments
    for m in re.finditer(r'(void \w+\((?:float|int|u32|s32|short|u16) \w+(?:, (?:float|int|u32|s32|short|u16) \w+)+\) \{)[^{}]*\}',t):
        out.append(t[:m.end(1)]+' __builtin_memset(this, 0, sizeof(*this)); }'+t[m.end():])
    # and back: a memset of the first n bytes in another size
    return out
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t)
    if b in (0,9.0): return a,b,b
    for rnd in range(5):
        n=b; bx=None
        for x in var(t):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if bx is None: break
        t=bx; b=n
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(t)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(t)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split(); p='build/heron/uk/%s.cpp'%f[1]
        if float(os.environ.get('LO','0'))<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]):
            q=p if os.path.exists(p) else f[3]
            if var(open(q).read()): J.append((f[1],q))
    for w in W:
        if w not in [j[0] for j in J] and os.path.exists('build/heron/uk/%s.cpp'%w): J.append((w,'build/heron/uk/%s.cpp'%w))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
