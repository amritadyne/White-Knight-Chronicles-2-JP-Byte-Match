from hp2 import *
A='Ar() : d(0), n(0), c(0x80000000) {}'
ar=[A]+['Ar() { %s }'%' '.join(p) for p in itertools.permutations(('d = 0;','n = 0;','c = 0x80000000;'))]
i1b=i1+[('TR(int n) : m_8(0), m_12(n) {','TR(int n) : m_12(n) { m_8 = 0;'),('TR(int n) : m_8(0), m_12(n) {','TR(int n) : m_8(0) { m_12 = n;')]
b=rp(n1[0])(t)
o2=[(': m_8(0), m_12(0) {','{ '+x) for x in ('m_8 = 0; m_12 = 0;','m_12 = 0; m_8 = 0;')]
ty=[('struct SC : RO { int m_8, m_12;','struct SC : RO { %s'%x) for x in ('void* m_8; void* m_12;','void* m_8; int m_12;','int m_8; void* m_12;','struct E0 { E0() {} } e_; int m_8, m_12;')]+[('Ar<TR*> m_16; SC','struct Q : Ar<TR*> { Q() {} } m_16; SC'),('Ar<TR*> m_16; SC','Ar<u32> m_16; SC'),('int m_8, m_12; Ar<TR*> m_16; SC','struct Z { int a; int b; }; Z m_8; Ar<TR*> m_16; SC')]
J=[]
for m,a in enumerate(ar):
  for q,i in enumerate(i1b):
    for l,o in enumerate(o2):
      for k,y in enumerate(ty):
        s=rp((A,a),i,o,y)(b)
        if k==5: s=s.replace('m_16[k] = o;','m_16[k] = (u32)o;')
        if k==6: s=s.replace(o[1],'{ '+o[1][2:].replace('m_8','m_8.a').replace('m_12','m_8.b'))
        J.append((s,(m,q,l,k)))
ev(J,out='hp/f57',top=8); s=open(S+'/hp/f57.cpp').read(); raw(s,n=1,m=80)
