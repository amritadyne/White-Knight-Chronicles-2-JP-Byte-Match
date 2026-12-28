from n60 import *
B=[(x,n) for x,n in J if n[1] in (0,1,2) and n[0] in ('vv','r','un') and n[2]==(1 if n[0]=='r' else 0) and n[3]=='long' and n[4]==1]
J=[]
for x,n in B:
  i=x.index('int fn_00bde764'); a,b=x[:i],x[i:]
  for o in ('p->Pb::init(c) && p->he()','p->Pb::init(c) && q->he()','q->Pb::init(c) && p->he()','q->Pb::init(c) && q->he()'):
    for hh in ('(u32)p','(u32)q'):
      for kk in ('p)[3]','q)[3]'):
        for z in (0,1,2):
          y=b.replace('p->Pb::init(c) && p->he()',o).replace('(u32)p',hh); y=y.replace('*(void**)p)[3]','*(void**)'+kk); aa=a.replace('*(void**)p)[3]','*(void**)'+kk)
          if z==1: y=y.replace('Cf z; ','').replace('{\n  P* p','{\n  Cf z0; P* p').replace('Ob(z,','Ob(Cf(),').replace('Cf z0; ','')
          if z==2: y=y.replace('Cf z; ','const Cf& z = Cf(); ')
          for fl in ('-fno-exceptions','-fexceptions'):
              J.append((aa+y,n[:2]+(o,hh,kk,z,fl)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2',n[-1]])
    return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
if __name__=='__main__':
    R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
    open(S+'/bdi.cpp','w').write(J[R[0][2]][0]); print(R[0][1][-1])
