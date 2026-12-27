import bat,os
S=os.environ['S']
H='''#include "wkc2.h"
struct Fq; struct Ed; extern "C" { void fn_00b33864(Fq*, bool); void fn_00b34424(Ed*, bool); }
static void __attribute__((noinline)) stub_00b34424(Ed*, bool) { __asm__ volatile ("" : : : "memory"); }
struct Fq { char z[104]; }; struct Ed { char z[1448]; Fq m_1448; u32 m_1552, m_1556; XX };
'''
T=[('','void f(Ed* p) { if (p->m_1556 == 0) { stub_00b34424(p, 0); p->m_1556 = p->m_1552; } fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; }'),
('','void f(Ed* p) { if (p->m_1556) { fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; return; } stub_00b34424(p, 0); p->m_1556 = p->m_1552; fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; }'),
('','void f(Ed* p) { if (!p->m_1556) { stub_00b34424(p, 0); p->m_1556 = p->m_1552; } if (p->m_1556) { fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; } }'),
('void b() { fn_00b33864(&m_1448, 1); m_1556 = 0; }','void f(Ed* p) { if (p->m_1556 == 0) { stub_00b34424(p, 0); p->m_1556 = p->m_1552; } p->b(); }'),
('void b() { fn_00b33864(&m_1448, 1); m_1556 = 0; } void a() { if (m_1556 == 0) { stub_00b34424(this, 0); m_1556 = m_1552; } }','void f(Ed* p) { p->a(); p->b(); }'),
('u32 a() { if (m_1556 == 0) { stub_00b34424(this, 0); m_1556 = m_1552; } return m_1556; } void b() { a(); fn_00b33864(&m_1448, 1); m_1556 = 0; }','void f(Ed* p) { p->b(); }'),
('u32 a() { if (m_1556) return m_1556; stub_00b34424(this, 0); m_1556 = m_1552; return m_1556; } void b() { a(); fn_00b33864(&m_1448, 1); m_1556 = 0; }','void f(Ed* p) { p->b(); }'),
('void b() { fn_00b33864(&m_1448, 1); m_1556 = 0; }','void f(Ed* p) { if (p->m_1556) p->b(); else { stub_00b34424(p, 0); p->m_1556 = p->m_1552; p->b(); } }')]
O=[]
for x,f in T:
  h=H.replace('XX',x)
  if 0 and 'stub_00b34424(this' in x: h=h.replace('struct Fq {','struct Ed; static void __attribute__((noinline)) stub_00b34424(Ed*, bool); struct Fq {',1)
  O.append(h+f+'\n// as ._Z1fP2Ed 00b34598\n')
O+=[o.replace('if (p->m_1556 == 0)','if (__builtin_expect(p->m_1556 == 0, 1))').replace('if (p->m_1556)','if (__builtin_expect(p->m_1556 != 0, 1))').replace('if (m_1556)','if (__builtin_expect(m_1556 != 0, 1))').replace('if (m_1556 == 0)','if (__builtin_expect(m_1556 == 0, 0))') for o in O]
O+= [o.replace('m_1552, m_1556;','m_1552; volatile u32 m_1556;') for o in O]
O+= [o.replace('u32 m_1552; volatile','volatile u32 m_1552; volatile') for o in O[16:]]
r,D=bat.score('00b34598',O,fl=['-O2']); print(r)
for k in sorted(range(len(r)),key=lambda k:r[k])[:3]:
  if r[k]<999: print(k); bat.show('00b34598',D[k],700)
k=r.index(min(r)); open(S+'/keep/hj_00b34598.cpp','w').write(O[k])
