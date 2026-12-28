from hv1 import *; import re
b=open(S+'/hp/ig5.cpp').read(); init('00d11bc0',b); J=[(b,'0')]
lp=re.search(r'for \(long i = m_16.*?\) \{',b).group(0); print(lp)
d1='struct Pm {'
okl=re.search(r'bool ok\([^{]*\) const \{.*?\}',b).group(0)
A={'dir':lp.replace('m_16.ok(i)','(int)i <= m_16.m_h'),'dirr':lp.replace('m_16.ok(i)','m_16.m_h >= (int)i')}
for n,l in A.items(): J.append((b.replace(lp,l),n))
al='struct Pb { Pe* m_d; int m_n; int m_h; bool ok(long i) const { return (int)i <= m_h; } }; struct Pm {'
J.append((b.replace(d1,al).replace(lp,lp.replace('m_16.ok(i)','((const Pb&)m_16).ok(i)')),'castb'))
J.append((b.replace(d1,al).replace(lp,lp.replace('m_16.ok(i)','reinterpret_cast<const Pb*>(&m_16)->ok(i)')),'castp'))
for n,o in (('vol','bool ok(long i) const { return (int)i <= *(const volatile int*)&m_h; }'),('ptr','bool ok(long i) const { const int* p = &m_h; return (int)i <= *p; }'),('cast','bool ok(long i) const { return (int)i <= *(const int*)((const char*)this + 8); }'),('idx','bool ok(long i) const { return (int)i <= (&m_n)[1]; }'),('u','bool ok(long i) const { return (int)i <= (int)*(const u32*)&m_h; }'),('l','bool ok(long i) const { return i <= *(const long*)&m_h; }')):
  J.append((b.replace(okl,o),n))
  J.append((b.replace(okl,o).replace('((const Ti*)(u32)t)','((const Ti*)(u32)t)'),n))
# base class with scan
x=b.replace(d1,'struct Pc { Pe* m_d; int m_n; int m_h; }; struct Pm : Pc {').replace('struct Pm : Pc { Pe* m_d; int m_n; int m_h;','struct Pm : Pc {'); J.append((x,'base'))
J.append((x.replace(okl,'bool ok(long i) const { return (int)i <= Pc::m_h; }'),'base2'))
m28=[('m_28.clr();','{ Sm& z = m_28; z.clr(); }')]
R=ev(J,out='hp/ig6',top=14); s=open(S+'/hp/ig6.cpp').read(); show(s)
for n in ('castb','l','dir'):
  print('-----',n); s=[x for x,k in J if k==n][0]; show(s)
