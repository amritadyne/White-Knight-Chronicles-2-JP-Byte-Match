from hp2 import *
A='Ar() : d(0), n(0), c(0x80000000) {}'
b=rp(n1[0],i1[1],(A,'Ar() { n = 0; d = 0; c = 0x80000000; }'))(t)
O=': m_8(0), m_12(0) {'
V={'base':'{ m_8 = 0; m_12 = 0;','memset':'{ __builtin_memset(&m_8, 0, 8);','loop':'{ for (int z = 0; z < 2; z++) (&m_8)[z] = 0;','if':'{ if (m_16.n == 0) { m_8 = 0; m_12 = 0; }','ifc':'{ if (m_16.c < 0) { m_8 = 0; m_12 = 0; }','dw':'{ do { m_8 = 0; m_12 = 0; } while (0);','ss0':'{ m_16.n = 0; m_8 = 0; m_12 = 0;','cl':'{ { const int q = m_16.n; for (int z = 0; z < q; z++) { m_16.d[z]->remr(); } } m_8 = 0; m_12 = 0;','long':'{ m_8 = 0L; m_12 = (int)0ULL;','vol':'{ *(volatile int*)&m_8 = 0; *(volatile int*)&m_12 = 0;','bool':'{ m_8 = m_16.n; m_12 = m_16.n;','sz':'{ m_12 = m_8 = m_16.size();','neg':'{ m_8 = m_12 = m_16.cap();','cap':'{ m_12 = m_8 = m_16.cap();','flt':'{ union { float f; int i; } u; u.f = 0; m_8 = u.i; m_12 = u.i;'}
J=[(rp((O,x))(b),k) for k,x in V.items()]
for k in ('base','sz','cap','loop'):
  J.append((rp((O,V[k]),('Ar<TR*> m_16; SC','Ar<TR*> m_16; char pad[64]; SC'))(b),k+'_pad'))
ev(J,out='hp/f57',top=18); s=open(S+'/hp/f57.cpp').read(); raw(s,n=1,m=50)
