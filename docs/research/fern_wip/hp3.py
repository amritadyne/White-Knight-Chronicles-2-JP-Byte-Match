from hp2 import *
A='Ar() : d(0), n(0), c(0x80000000) {}'
ar=[A]+['Ar() { %s }'%' '.join(p) for p in itertools.permutations(('d = 0;','n = 0;','c = 0x80000000;'))]+['Ar() : c(0x80000000), n(0), d(0) {}','Ar() { d = 0; n = 0; c = 0x80000000; } Ar(int) { }','Ar() { n = 0; d = 0; c = 0; c |= 0x80000000; }']
b=rp(i1[0],n1[0])(t)
o2=[(': m_8(0), m_12(0) {','{ '+x) for x in ('m_8 = 0; m_12 = 0;','m_12 = 0; m_8 = 0;','cl();','cl2(0);','cl2(0, 0);')]
ex='void cl() { m_8 = 0; m_12 = 0; } void cl2(int a, int b = 0) { m_8 = a; m_12 = b; } SC(const CI& i, int n);'
ty=[('struct SC : RO { int m_8, m_12;','struct SC : RO { %s m_8; %s m_12;'%x) for x in (('int','int'),('void*','int'),('int','void*'),('u32','int'))]
J=[(rp((A,a),o,('SC(const CI& i, int n);',ex),y)(b),(m,l,k)) for m,a in enumerate(ar) for l,o in enumerate(o2) for k,y in enumerate(ty)]
ev(J,out='hp/f57'); s=open(S+'/hp/f57.cpp').read(); raw(s,n=1,m=80)
