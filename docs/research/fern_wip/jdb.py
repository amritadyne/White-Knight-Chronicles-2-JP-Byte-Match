from jd6 import *
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t); o=re.search(r'struct M0 \{.*\n',t).group(0)
F='u32 z[68]; void* m_280; u32 q;'
for c in ('struct M0 { u32 zz; %s M0() : m_280(0) {} virtual ~M0(); virtual void m0(); }; struct M1 : M0 { M1() {} virtual ~M1() {} virtual void m0(); }; struct Mk : M1 { Mk() {} virtual ~Mk(); virtual void m0(); };\n'%F,
 'struct M0 { u32 zz; %s M0() {} virtual ~M0(); virtual void m0(); }; struct M1 : M0 { M1() { } virtual ~M1() {} virtual void m0(); }; struct Mk : M1 { Mk() { m_280 = 0; } virtual ~Mk(); virtual void m0(); };\n'%F):
  print('---'); raw(t.replace(o,c),n=0,m=60)
