from hv1 import *; from cds import *
b=open(S+'/hp/cds.cpp').read()

import re
m=re.search(r'Is::Is\(RO\* const\* e, int n, const hkV& g\) (\{.*?m_48 = g;)',b); INI=m.group(1); print(INI)
VAR=[INI]
F='hkBool m_0, m_1; s16 m_2; void* m_4; s16 m_8, m_10; void* m_12; void* m_16; RO** m_20; int m_24; hkBool m_28x, m_29, m_30; char x; hkV m_32, m_48;'
assert F in b
b2=b.replace('struct Is { '+F,'struct Ib { /*F1*/ /*IC*/ }; struct Is : Ib { /*F2*/').replace(INI,'/*DI*/{ /*BD*/')
def mk(cut,ic,di,bd):
  k=F.index(cut) if cut else len(F)
  return b2.replace('/*F1*/',F[:k]).replace('/*F2*/',F[k:]).replace('/*IC*/',ic).replace('/*DI*/',di).replace('/*BD*/',bd)
J=[]
Z=['m_2 = 0;','m_4 = 0;','m_8 = 0;','m_10 = 1;','m_12 = 0;','m_16 = 0;']; B=['m_0 = true; m_1 = true;','m_1 = true; m_0 = true;']
i=0
for cut in (None,'RO** m_20','int m_24','hkV m_32'):
  for bb in B:
    for zz in (Z,Z[::-1],['m_16 = 0;','m_2 = 0;','m_8 = 0;','m_10 = 1;','m_12 = 0;','m_4 = 0;'],['m_2 = 0; m_4 = 0;','m_12 = 0; m_16 = 0; m_8 = 0; m_10 = 1;']):
      for w in range(4):
        ar=' '.join([bb]+zz) if w<2 else ' '.join(zz+[bb]); v48=' m_48 = g;'
        if cut is None: 
          J.append((mk(cut,'Ib() { %s }'%ar,'',v48),(cut,i))); J.append((mk(cut,'Ib(const hkV& g) { %s m_48 = g; }'%ar,': Ib(g) ',''),(cut,i,'g')))
          J.append((mk(cut,'Ib() {}','',ar+v48),(cut,i,'e')))
        else: J.append((mk(cut,'Ib() { %s }'%ar,'',v48),(cut,i))); J.append((mk(cut,'Ib() {}','',ar+v48),(cut,i,'e')))
        i+=1
init('00d82aa8',b); ev(J,out='hp/hw3',top=8); raw(open(S+'/hp/hw3.cpp').read(),n=0,m=60)
