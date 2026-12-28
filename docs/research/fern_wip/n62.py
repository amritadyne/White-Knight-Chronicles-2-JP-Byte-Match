from n60 import *
import difflib
B=[(x,n) for x,n in J if n[3]=='long' and n[4]==1]
J=[]
for x,n in B:
  i=x.index('int fn_00bde764'); a,b=x[:i],x[i:]
  for hh in (0,1,2,3):
    y=b
    if hh==1: y=y.replace('p->he()','q->he()').replace('p->a_','q->a_').replace('p->b_','q->b_').replace('p->c_','q->c_')
    if hh==2: y=y.replace('(P* q, const','(P* p, const').replace('P* p = q;','P* q = p;').replace('p->Pb::init','q->Pb::init')
    if hh==3: y=y.replace('(P* q, const','(P* p, const').replace('P* p = q;','P* q = p;')
    J.append((a+y,n+(hh,)))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(len(J),*R[:12],sep='\n')
for z in range(5): print(z,[r for r in R if r[1][1]==z][:1])
open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
print('----')
for k in CF: print(k,[r for r in R if r[1][0]==k][:1])
r=[r for r in R if r[1][:3]==('vv',0,0)][0]; open(S+'/bdj.cpp','w').write(J[r[2]][0])
