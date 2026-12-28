import os,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00b60c94'); s=open(S+'/ty/00b60c94_008.cpp').read(); J=[]
for rt,o,rv,c1,c2,pt in itertools.product(('int','u32','long','unsigned long','void*','bool'),('p->m_24 = 0; p->m_28 = 0;','p->m_28 = 0; p->m_24 = 0;','p->m_24 = p->m_28 = 0;','p->m_28 = p->m_24 = 0;'),('int r = (int)fn','long r = (long)fn','u32 r = (u32)fn'),('if (r != 0) return -4;','if (__builtin_expect(r != 0, 0)) return -4;','if (r == 0) {} else return -4;'),('return p->m_8;','return ((Pk*)h__)->m_8;'),(0,1)):
    x=s.replace('int f(Pk*',rt+' f(Pk*').replace('p->m_24 = 0; p->m_28 = 0;',o).replace('int r = (int)fn',rv).replace('if (r != 0) return -4;',c1).replace('return p->m_8;',c2)
    if pt: x=x.replace('int m_24, m_28;','u32 m_24, m_28;')
    J.append((x,(rt,o,rv,c1,c2,pt)))
def g(t):
    k,(x,n)=t; q=swd.compf('_Z1fP2Pkj',k,x,['-O2','-fpermissive']); return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
R=sorted(ThreadPool(2).map(g,list(enumerate(J)))); print(R[:3])
open(S+'/ty/00b60c94_%03d.cpp'%R[0][0],'w').write(J[R[0][2]][0])
