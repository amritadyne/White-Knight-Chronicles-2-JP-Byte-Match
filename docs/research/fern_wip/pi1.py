import ph9
from ph9 import *
B1=list(dict.fromkeys(ph9.L))[192]; F.clear(); L=[]
f0=[f for f in fs if f in B1][0]
for t1 in ('bool f1','u8 f1','volatile u8 f1','volatile bool f1','s8 f1'):
  for t2 in ('bool f2','u8 f2','volatile bool f2','volatile u8 f2','s8 f2'):
    y=B1.replace('u8 f1',t1).replace('u8 f2',t2)
    for f in fs+['{ f1 = false; f2 = false; }']: L.append(y.replace(f0,f))
    z=y.replace(t2+'; T(void* o)','T(void* o)').replace('struct Q { u64 z[3];','struct Q { u64 z[3]; '+t2+';')
    L+=[z.replace(f0,'{ f1 = 0; q.f2 = 0; }'),z.replace(f0,'{ f1 = 0; }').replace('fn_00ae2454(this, a, t, 0);','fn_00ae2454(this, a, t, 0); f2 = 0;'),z.replace(f0,'{ q.f2 = 0; f1 = 0; }')]
add('00acb738',L)
B2=B1.replace('fn_00acb738','x')
L=[]
for y in F['00acb738'][:40]:
  for s in ('q(sg.al','q(r.al','q(a.al'):
    for w in ('','this'):
      x=y.replace('q(sg.al',s)
      if w: x=x.replace('T::T(void* o) : Bt(o), rw(','T::T(void* o) : Bt(o), rw(').replace('r(sg.al','r(a.al')
      L.append(x)
add('00acb620',L)
if __name__=='__main__': run(2200)
