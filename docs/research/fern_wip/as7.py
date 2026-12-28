import bat,os,re,itertools
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c39560');s=open(S+'/as1x.cpp').read()
b='T* p = r.f + size();\n                copy(r.f, p, f);\n                l = ucopy(p, r.l, l);'
b1='T* p = copy(r.f, r.l, f);'; assert b in s and b1 in s
SG=['T* a, T* b, T* d','const T* a, const T* b, T* d','const T* a, T* b, T* d','T* a, const T* b, T* d','It a_, It b_, T* d','It a_, T* b, T* d','void* a_, void* b_, T* d','u32 a_, u32 b_, T* d','void* a_, T* b, T* d','T* const a_, T* const b, T* d','T* a, T* b, void* d_','T* a_, T* b_, T* d']
PR=['','','','','T* a = a_.p; T* b = b_.p;','T* a = a_.p;','T* a = (T*)a_; T* b = (T*)b_;','T* a = (T*)a_; T* b = (T*)b_;','T* a = (T*)a_;','T* a = a_;','T* d = (T*)d_;','const T* a = a_; const T* b = b_;']
LP=['for (; a != b; ++d, ++a) *d = *a;','while (a != b) *d++ = *a++;','for (; a != b; ++a) { *d = *a; ++d; }','for (const T* q = a; q != b; ++d, ++q) *d = *q;','for (T* q = (T*)a; q != b; ++d, ++q) *d = *q;']
BR=['T* p = r.f + size(); C(r.f, p, f); l = ucopy(p, r.l, l);','const T* p = r.f + size(); C(r.f, (T*)p, f); l = ucopy((T*)p, r.l, l);','T* q = r.f; T* p = q + size(); C(q, p, f); l = ucopy(p, r.l, l);','u32 n = size(); C(r.f, r.f + n, f); l = ucopy(r.f + n, r.l, l);']
J=[]
for i,(g,p) in enumerate(zip(SG,PR)):
  for j,lp in enumerate(LP):
    for k,br in enumerate(BR):
      for m in (0,1):
        c='struct It { union { T* p; u32 u; }; It(T* q) { p = q; } };\n    static T* copy1(%s) { %s %s return d; }\n    void clear() {'%(g,p,lp)
        x=br.replace('C(','copy1(')
        if 'u32 a_' in g: x=re.sub(r'copy1\((.*?), (\(T\*\)p|p|r\.f \+ n), f\)',r'copy1((u32)\1, (u32)(\2), f)',x)
        z=s.replace(b,x).replace('    void clear() {','    '+c)
        if m:
            y='T* p = copy1(r.f, r.l, f);' if 'u32 a_' not in g else 'T* p = copy1((u32)r.f, (u32)r.l, f);'
            z=z.replace(b1,y)
        J.append((i,j,k,m,z))
def f(t):
    n,x=t; r=compf('fn_00c39560',n,x[-1],['-O2'])
    if r=='x': return (9999,0)+x
    return (bat.sc(T,r[1])+3*abs(len(r[1])-228),any(re.match('bne cr7',u) and re.match(r'mr r3,r7',v) for u,v in zip(r[1],r[1][1:])))+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print(len(R),[x[:6] for x in R[:6]],sum(x[0]==9999 for x in R)); G=[x for x in R if x[1]]; print([x[:6] for x in G[:8]]); open(S+'/as8.cpp','w').write((G or R)[0][-1]); print([e[-200:] for e in ERR[:1]])
