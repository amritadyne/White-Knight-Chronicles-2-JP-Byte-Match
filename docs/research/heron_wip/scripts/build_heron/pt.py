"""pt.py MAX [ADDR...]: u32 members and callee parameters that are pointers (void*), and same-file void stubs that return a value.
An argument loaded from a pointer member is emitted earlier than a u32 one."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def args(t,i):
    # i: index after '('; returns list of (start,end), end
    d=0; a=i; o=[]; k=i
    while k<len(t):
        c=t[k]
        if c in '([{': d+=1
        elif c in ')]}':
            if d==0: o.append((a,k)); return o,k
            d-=1
        elif c==',' and d==0: o.append((a,k)); a=k+1
        k+=1
    return o,k
DECL=re.compile(r'\b((?:const )?\w+ ?\*?) ?((?:fn_|stub_)[0-9a-f]{8})\(')
def decls(t):
    D={}
    for m in re.finditer(r'(?<=[;{}] )(?:extern )?(?:const )?(?:void|int|u32|bool|u8|s8|u16|s16|float|char|\w+)[ *]+(fn_[0-9a-f]{8})\(',t):
        A,e=args(t,m.end())
        if t[e+1:e+2]==';' or t[e+1:e+9].startswith(' throw'): D.setdefault(m[1],(m.end(),A))
    return D
def var(t):
    out=[]; i0=t.find('#include "wkc2.h"'); D=decls(t)
    # member -> pointer
    for m in re.finditer(r'(?<=[;{] )u32 (\w+(?:, \w+)*);',t):
        if m.start()<i0: continue
        L=m[1].split(', ')
        for f in L:
            use=[]
            for f2,(s,A) in D.items():
                for c in re.finditer(f2+r'\(',t):
                    if c.end()==s: continue
                    B,_=args(t,c.end())
                    for k,(a,b) in enumerate(B):
                        if re.search(r'(?:->|\.)%s$'%f,t[a:b].strip()) and k<len(A): use.append((f2,k))
            if not use: continue
            j=L.index(f); ds=''
            if L[:j]: ds+='u32 '+', '.join(L[:j])+'; '
            ds+='void* '+f+';'
            if L[j+1:]: ds+=' u32 '+', '.join(L[j+1:])+';'
            ed=[(m.start(),m.end(),ds)]
            for f2,k in set(use):
                a,b=D[f2][1][k]
                if t[a:b].strip()=='u32': ed.append((a,b,t[a:b].replace('u32','void*')))
            x=t
            for a,b,r in sorted(ed,reverse=True): x=x[:a]+r+x[b:]
            out.append(x)
    # stub returns
    P=re.compile(r'static void (__attribute__\(\(noinline\)\)) (stub_[0-9a-f]{8})\(([^)]*)\) \{ __asm__ volatile ?\("" : *: ([^;]*?)\); \}')
    P0=re.compile(r'static void (__attribute__\(\(noinline\)\)) (stub_[0-9a-f]{8})\(([^)]*)\) \{ __asm__ volatile ?\(""\); \}')
    f=lambda m:'static int %s %s(%s) { int r_; __asm__ volatile("" : "=r"(r_) : %s); return r_; }'%(m[1],m[2],m[3],m[4])
    S=list(P.finditer(t))
    if len(S)>1: out.append(P.sub(f,t))
    for m in S: out.append(t[:m.start()]+f(m)+t[m.end():])
    return out[:40]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(6):
        n=b
        for x in var(best):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]; J=[]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp')]
    for a in W:
        if os.path.exists('build/try/ti/done/%s.cpp'%a): continue
        for p in ('build/heron/uk/%s.cpp'%a,'build/heron/uh/%s.cpp'%a):
            if os.path.exists(p): J.append((a,p)); break
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('ALLDONE')
