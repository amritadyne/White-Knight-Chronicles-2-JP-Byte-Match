import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n773; from n773 import *
L=open(S+'/near_0102fb0c_4.cpp').read().split('\n'); IT2='\n'.join(L[7:24]).replace('0102fb0c','A').replace('__asm__("fn_0102b3c0")','__asm__("fn_0102b3c0")')
IT2=IT2.replace('_A','_A').replace('  bool eq(','  bool eqx(').replace('  bool ne(','  bool eq(const Ii_A& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }\n  bool ne(').replace('return !eq(r)','return !eqx(r)')
def go(cmp,o,n,g=lambda t:t):
  n770.IT=IT2; t=f0(cmp,0)(mk4(OQ[o],lambda t:t.replace('eqx(','eqQ('))).replace('eqQ(','eqx('); return g(pad(t,n))
G={'0':lambda t:t,'1':lambda t:t.replace('!f.eqx(l)','f.ne(l)'),'2':lambda t:re.sub(r'!f\.eqx\(l\)','!(f.eqx(l))',t)}
if __name__=='__main__':
  J=[(go(c,o,n,G[g]),'%s%d%s%d'%(g,c,o,n)) for g in '01' for c in range(4) for o in 'JKd' for n in (0,150,300,450)]
  r=shape(A,SY,J,['-O2']); print([x[:2] for x in r][:24]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
