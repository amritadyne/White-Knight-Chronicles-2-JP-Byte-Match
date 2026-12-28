import os,itertools,re,bat
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];s=open(S+'/rs2.cpp').read();T=bat.target('00c3128c')
i=s.index('    GV_AI static T* ucopy(');j=s.index('    }\n',i)+6; U=s[i:j]; print(U)
SG=[('T* d','T* nx = d;'),('T* d','T* const nx = d;'),('T* const d0','T* d = d0; T* nx = d;'),('T* const d0','T* d = d0; T* nx = d0;'),('T* const nx','T* d = nx;'),('T* nx','T* d = nx;'),('void* d0','T* d = (T*)d0; T* nx = d;'),('void* d0','T* nx = (T*)d0; T* d = nx;'),('void* d0','T* nx = (T*)d0; T* d = (T*)d0;'),('u32 d0','T* d = (T*)d0; T* nx = d;'),('u32 d0','T* nx = (T*)d0; T* d = (T*)d0;'),('T* d','const T* nx0 = d; T* nx = (T*)nx0;')]
IT=['for (; a != b; ++d, ++a) construct(d, *a);','for (; a != b; ++a, ++d) construct(d, *a);','for (; a != b; ++a) { construct(d, *a); d++; }','while (a != b) { construct(d++, *a++); }','for (; a != b; ++a) construct(d++, *a);','for (T* q = a; q != b; ++d, ++q) construct(d, *q);']
CT=['for (T* q = nx; q != d; ++q) destroy1(q);','destroy((T*)nx, d);','for (T* q = nx; q != d; ++q) q->~T();']
RT=[('T*','return d;'),('void',''),('T*','T* r = d; return r;')]
CS=['ucopy(f, l, nv);','T* p = ucopy(f, l, nv); (void)p;','T* p = nv; p = ucopy(f, l, p);','T* p = nv; ucopy(f, l, p);','T* const p = nv; ucopy(f, l, p);']
C0=re.search(r'try \{ ucopy\w*\(.*?\); \}',s)[0]; print(C0)
J=[]
for a,b,c,d,e in itertools.product(range(len(SG)),range(len(IT)),range(len(CT)),range(len(RT)),range(len(CS))):
    if RT[d][0]=='void' and 'p = uc' in CS[e]: continue
    u='    GV_AI static %s ucopy(T* a, T* b, %s)\n    { %s try { %s } catch (...) { %s throw; } %s }\n'%(RT[d][0],SG[a][0],SG[a][1],IT[b],CT[c],RT[d][1])
    cs=CS[e]
    if 'u32 d0' in SG[a][0]: cs=cs.replace('l, nv)','l, (u32)nv)').replace('l, p)','l, (u32)p)')
    J.append((a,b,c,d,e,s[:i]+u+s[j:].replace(C0,'try { '+cs+' }')))
print(len(J))
def f(t):
    n,x=t; r=compf('fn_00c3128c',n,x[-1],['-O2']); return ((bat.sc(T,r[1])+3*abs(len(T)-len(r[1])) if r!='x' else 9999),)+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print([x[:6] for x in R[:8]]); open(S+'/rs4.cpp','w').write(R[0][6]); print([e[-200:] for e in ERR[:1]])
