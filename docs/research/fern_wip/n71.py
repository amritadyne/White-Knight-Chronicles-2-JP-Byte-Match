from n65 import *
s=open(S+'/ty/00bde764_028.cpp').read(); J=[]
K=['((%s (*)(%s))((void**)*(void**)%s)[3])((%s)h)'%(r,a,o,a if a!='P*' else 'P*)(u32') for r in ('void','int') for a in ('long long','u32','P*') for o in ('p','(u32)h')]
K+=['((void (***)(long long))p)[0][3](h)','((void (***)(P*))p)[0][3]((P*)(u32)h)']
lc=re.search(r'if \(!p->c_\) \{ KILL; return 0; \}\n(.*?)    return 1;\n  \}\n  return 0;\n',s,re.S); lk=lc[1]
for li,l in enumerate([lc[0],'if (p->c_) { '+lk+' return 1; } KILL; return 0;\n } return 0;\n']):
  p=s.replace(lc[0],l).split('KILL;')
  for t in itertools.product(range(len(K)),repeat=2): 
    for u in {(t[0],t[0],t[1]),(t[0],t[1],t[1])}: J.append((p[0]+K[u[0]]+';'+p[1]+K[u[1]]+';'+p[2]+K[u[2]]+';'+p[3],(li,)+u))
TT=T[-34:]
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions','-fpermissive'])
    if q=='x': return (9999,9999,n,k)
    return (bat.sc(TT,q[1][-34:]),bat.sc(T,q[1]),n,k)
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1]); print(sorted(R,key=lambda r:r[1])[:4])
open(S+'/bdk.cpp','w').write(J[sorted(R,key=lambda r:r[1])[0][3]][0])
