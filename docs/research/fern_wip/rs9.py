import os,itertools,re,bat
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];s=open(S+'/rs6.cpp').read();T=bat.target('00c3128c')
i=s.index('    GV_AI static T* ucopy(');j=s.index('    T* begin_()')
C=re.search(r'    static void construct\(.*',s)[0]; C0='try { ucopy(f, l, nv); }'
CON=[C,'    static void construct(T* p, const T& v) { new (p) T(v); }','    static void construct(T* p, const T& v) { void* q = p; new (q) T(v); }','    static void construct(It p, const T& v) { new (p.p) T(v); }','    static void construct(void* p, const T& v) { new (p) T(v); }']
SA=[('It a','It b','','a.p','b.p'),('It a','T* b','','a.p','b'),('Itc a','Itc b','','a.p','b.p'),('It a0','It b','It a = a0;','a.p','b.p')]
DD=[('T* d','T* nx = d;','d','nx'),('It d','T* nx = d.p;','d.p','nx'),('It d','It nx = d;','d.p','nx.p'),('T* d','It nx = d;','d','nx.p'),('T* d0','It d = d0; It nx = d;','d.p','nx.p'),('T* d0','It d = d0; T* nx = d0;','d.p','nx'),('T* d','T* const nx = d;','d','nx')]
LP=['for (; A != B; ++D, ++A) construct(D, *A);','while (A != B) { construct(D, *A); ++A; ++D; }','for (; A != B; ++D, ++A) { T* q = D; construct(q, *A); }']
CT=['for (; N != D; ++N) destroy1(N);','for (T* q = N; q != D; ++q) destroy1(q);','destroy(N, D);']
J=[]
for a,d,l,c,t in itertools.product(range(4),range(7),range(3),range(5),range(3)):
    A=SA[a];Dd=DD[d]
    if d==6 and t==0: continue
    def r_(x): return re.sub(r'\b[ABDN]\b',lambda m:{'A':A[3],'B':A[4],'D':Dd[2],'N':Dd[3]}[m[0]],x)
    u='    struct It { union { T* p; u32 u; }; It(T* q) { p = q; } };\n    struct Itc { union { const T* p; u32 u; }; Itc(const T* q) { p = q; } };\n'+CON[c]+'\n    GV_AI static T* ucopy(%s, %s, %s)\n    { %s %s try { %s } catch (...) { %s throw; } return %s; }\n'%(A[0],A[1],Dd[0],A[2],Dd[1],r_(LP[l]),r_(CT[t]),Dd[2])
    J.append((a,d,l,c,t,s[:i].replace(C,'')+u+s[j:]))
print(len(J))
def f(t):
    n,x=t; r=compf('fn_00c3128c',n,x[-1],['-O2']); return ((bat.sc(T,r[1])+3*abs(len(T)-len(r[1])) if r!='x' else 9999),)+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print([x[:6] for x in R[:8]],sum(x[0]==9999 for x in R)); open(S+'/rs10.cpp','w').write(R[0][6]); print([e[-200:] for e in ERR[:1]])
