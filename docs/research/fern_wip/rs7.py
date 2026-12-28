import os,itertools,re,bat
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];s=open(S+'/rs6.cpp').read();T=bat.target('00c3128c')
i=s.index('    GV_AI static T* ucopy(');j=s.index('    T* begin_()')
C=re.search(r'    static void construct\(.*',s)[0]; C0='try { ucopy(f, l, nv); }'; assert C0 in s
SA=[('T* a','','a'),('const T* a','','a'),('void* a0','T* a = (T*)a0;','a'),('u32 a0','T* a = (T*)a0;','a'),('T* const a0','T* a = a0;','a'),('const T* a0','T* a = (T*)a0;','a'),('It a','','a.p')]
LP=['for (; X != b; ++d, ++X) construct(d, *X);','for (; X != b; ++X, ++d) construct(d, *X);','while (X != b) { construct(d, *X); ++X; ++d; }','for (; X != b; d++, X++) construct(d, *X);','for (; X != b; ++d) { construct(d, *X); X = X + 1; }','for (; X != b; ++d, ++X) { const T* z = X; construct(d, *z); }','for (; X != b; ++d, ++X) construct(d, (const T&)*(const T*)X);','for (; X != b; ++d, X += 1) { T* z = X; construct(d, *z); }','for (; X != b; ++d) construct(d, *X++);']
CON=[C,'    static void construct(T* p, const T& v) { void* q = p; new (q) T(v); }','    static void construct(T* p, const T& v) { void* q = p; const T* w = &v; new (q) T(*w); }','    static void construct(T* p, T& v) { void* q = p; new (q) T(v); }','    static void construct(T* p, T* v) { void* q = p; new (q) T(*v); }','    static void construct(T* p, const T* v) { void* q = p; new (q) T(*v); }','    static void construct(void* p, const T& v) { T* q = (T*)p; new (q) T(v); }']
B=['T* b','const T* b','T* const b']
J=[]
for a,l,c,b in itertools.product(range(len(SA)),range(len(LP)),range(len(CON)),range(len(B))):
    lp=LP[l].replace('X',SA[a][2])
    if c in(4,5): lp=re.sub(r'construct\(d, (\(const T&\))?\*',lambda m:'construct(d, ',lp)
    if c==3 and l in (5,6): continue
    if a==1 and c in (3,4): continue
    u='    struct It { union { T* p; u32 u; }; It(T* q) { p = q; } };\n    GV_AI static T* ucopy(%s, %s, T* d)\n    { %s T* nx = d; try { %s } catch (...) { for (T* q = nx; q != d; ++q) destroy1(q); throw; } return d; }\n'%(SA[a][0],B[b],SA[a][1],lp)
    z=s[:i]+u+s[j:]; z=z.replace(C,CON[c])
    if a==3: z=z.replace(C0,'try { ucopy((u32)f, l, nv); }')
    J.append((a,l,c,b,z))
print(len(J))
def f(t):
    n,x=t; r=compf('fn_00c3128c',n,x[-1],['-O2']); return ((bat.sc(T,r[1])+3*abs(len(T)-len(r[1])) if r!='x' else 9999),)+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print([x[:5] for x in R[:8]],sum(x[0]==9999 for x in R)); open(S+'/rs8.cpp','w').write(R[0][5]); print([e[-200:] for e in ERR[:1]])
