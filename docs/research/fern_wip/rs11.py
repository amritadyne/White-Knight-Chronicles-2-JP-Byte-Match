import os,itertools,re,bat
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];s=open(S+'/rs10.cpp').read();T=bat.target('00c3128c')
i=s.index('    GV_AI static T* ucopy(');j=s.index('    T* begin_()'); C0='try { ucopy(f, l, nv); }'; assert C0 in s
CO=re.search(r'    static void construct\(.*',s)[0]
CON=[CO,'    static void construct(T* p, const T& v) { new (p) T(v); }','    static void construct(T* p, const T& v) { void* q = p; new (q) T(v); }']
V={}
def add(n,sig,pre,body,ct,post='return d;',call=None): V[n]=(sig,pre,body,ct,post,call)
L='for (; a != b; ++d, ++a) construct(d, *a);'
for cn,ct in {'n':'for (; nx != d; ++nx) destroy1(nx);','reuse':'for (a = nx; a != d; ++a) destroy1(a);','dead':'T* z = a; for (; nx != d; ++nx) destroy1(nx); (void)z;','dead2':'if (a == b) ; for (; nx != d; ++nx) destroy1(nx);','dead3':'++a; for (; nx != d; ++nx) destroy1(nx);','fn':'dd(nx, d, a);'}.items():
  for pn,(sig,pre) in {'T':('T* a, T* b','T* nx = d;'),'nxa':('T* a, T* b','T* nx = d; T* a0 = a; (void)a0;'),'It':('It a_, It b_','T* a = a_.p; T* b = b_.p; T* nx = d;'),'It1':('It a_, T* b','T* a = a_.p; T* nx = d;'),'const':('const T* a0, const T* b','T* a = (T*)a0; T* nx = d;')}.items():
    for ln,l in {'0':L,'w':'while (a != b) { construct(d, *a); ++d; ++a; }','t':'for (; a != b; ++d) { T* q = a; ++a; construct(d, *q); }','p':'for (; a != b; ++d) construct(d, *a++);','q':'for (T* q = a; q != b; ++d, ++q) { a = q; construct(d, *q); }','r':'for (T* q = a; q != b; ++d) { a = q; construct(d, *a); q = a + 1; }'}.items():
        add((cn,pn,ln),sig,pre,l,ct)
J=[]
for k,(sig,pre,l,ct,post,call) in V.items():
  for c in range(3):
    u='    GV_AI static void dd(T* a, T* b, T* c) { for (; a != b; ++a) destroy1(a); }\n    GV_AI static T* ucopy(%s, T* d)\n    { %s try { %s } catch (...) { %s throw; } %s }\n'%(sig,pre,l,ct,post)
    J.append((k,c,(s[:i]+u+s[j:]).replace(CO,CON[c])))
def f(t):
    n,x=t; r=compf('fn_00c3128c',n,x[-1],['-O2']); return ((bat.sc(T,r[1])+3*abs(len(T)-len(r[1])) if r!='x' else 9999),)+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print(len(J),[x[:3] for x in R[:8]],sum(x[0]==9999 for x in R)); open(S+'/rs12.cpp','w').write(R[0][3]); print([e[-200:] for e in ERR[:1]])
