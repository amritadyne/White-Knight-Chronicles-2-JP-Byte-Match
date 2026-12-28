import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n772; from n772 import *
P0='if (!got) peekx(); if (!r.got) r.peekx();'
EX={'0':P0,'1':'const Ii_A& t = *this; if (!t.got) t.peekx(); if (!r.got) r.peekx();','2':'if (!got) pk(this); if (!r.got) pk(&r);','3':'if (!got) ((Ii_A*)this)->peekx(); if (!r.got) ((Ii_A*)&r)->peekx();'}
def go(ex,cmp,o,n,g=lambda t:t):
  e=EQX.replace(P0,EX[ex]).replace('  E peekx() const __asm__("fn_0102b3c0");','  E peekx() const __asm__("fn_0102b3c0");\n  static E pk(const Ii_A* t) __asm__("fn_0102b3c0");')
  n770.IT=I0[:ii]+n670.EQ+e+I0[ii:]
  t=f0(cmp,0)(mk4(OQ[o],lambda t:t.replace('eqx(','eqQ('))).replace('eqQ(','eqx('); n770.IT=None
  return g(pad(t,n))
if __name__=='__main__':
  J=[]
  for ex in EX:
   for c in range(4):
    for o in 'JKd':
     for n in (0,150,300,450): J.append((go(ex,c,o,n),'%s%d%s%d'%(ex,c,o,n)))
  r=shape(A,SY,J,['-O2']); print([x[:2] for x in r][:24]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
