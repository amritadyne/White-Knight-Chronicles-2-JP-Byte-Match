from hp2 import *
A='Ar() : d(0), n(0), c(0x80000000) {}'
ar=['Ar() { %s }'%' '.join(p) for p in itertools.permutations(('d = 0;','n = 0;','c = 0x80000000;'))]
b=rp(n1[0],('struct SC : RO { int m_8, m_12;','struct SC : RO { float m_8, m_12;'))(t)
O=': m_8(0), m_12(0) {'; J=[]
for m,a in enumerate(ar):
  for q,i in enumerate(i1+[('m_16.ex2()','m_16.ex2()')]):
    for k,x in enumerate((O,'{ m_8 = 0; m_12 = 0;','{ m_12 = 0; m_8 = 0;','{ m_8 = m_12 = 0;')):
      J.append((rp((A,a),i,(O,x))(b),(m,q,k)))
ev(J,out='hp/f57',top=6); s=open(S+'/hp/f57.cpp').read(); raw(s,n=1,m=50)
