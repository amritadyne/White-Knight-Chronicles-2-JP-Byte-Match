from rf1 import *
import re
for a in ('00a73d20','00a73f04','00a76094'):
  s=open(S+'/best/%s.cpp'%a).read(); t=s.replace(' r.p = p; r.p = p +',' r.p = p +')
  V=[re.sub(r'Rg r; r\.n = (\d+);',r'Rg r; r.p = p; r.n = \1;',t),re.sub(r'Rg r; r\.n = (\d+);',r'Rg r; r.n = \1; r.p = p;',t)]
  V+=[re.sub(r'r\.p = p \+ (\d+); r\.n = (\d+);',r'r.n = \2; r.p = p + \1;',v) for v in V]
  V+=[re.sub(r'\b484 \+ p',r'p + 484',v) for v in V]
  try2(a,V,500)
s=open(S+'/best/00a33aa8.cpp').read(); import itertools
P=['c->m_372 = 8192;','c->m_360 = 0;','c->m_364 = 1;','c->m_368 = 8192;']; V=[s.replace(' '.join(P),' '.join(p)) for p in itertools.permutations(P)]; try2('00a33aa8',V,300)
s=open(S+'/best/00abedc8.cpp').read()
V=[s.replace('int n = fn_00bc8710(s); for (Nd* e = p->m_316;',x) for x in ('u32 n = fn_00bc8710(s); for (Nd* e = p->m_316;','u32 l = fn_00bc8710(s); Nd* e = p->m_316; int n = l; for (;','Nd* e; int n = fn_00bc8710(s); for (e = p->m_316;','const u32 n = fn_00bc8710(s); for (Nd* e = p->m_316;')]
V+=[v.replace('u32 fn_00bc8710(const char*)',d) for v in [s]+V for d in ('int fn_00bc8710(const char*)','u64 fn_00bc8710(const char*)','u32 fn_00bc8710(const char*) __attribute__((pure))','u32 fn_00bc8710(const char*) throw()')]
V+=[v.replace('int m_396','u32 m_396') for v in V]; try2('00abedc8',V,300)
s=open(S+'/best/00aa0cf8.cpp').read()
P=['g_01538b14_.m_44 = 4096;','g_01538b14_.m_48 = 4096;']
V=[s.replace(' '.join(P),x) for x in (' '.join(P[::-1]),'g_01538b14_.m_44 = g_01538b14_.m_48 = 4096;','g_01538b14_.m_48 = g_01538b14_.m_44 = 4096;')]; V+=[v.replace('for (int i = 0; i < 32; i++) {',x) for v in [s]+V for x in ('Se* e = (Se*)g_01538b14_.m_52; for (int i = 0; i < 32; i++, e++) {','for (u32 i = 0; i < 32; i++) {','for (int i = 0; i != 32; i++) {')]; V=[v.replace('Se* e = (Se*)&g_01538b14_.m_52[i];','') if 'i++, e++' in v else v for v in V]
V+=[v.replace('e->a = 4096; e->b = 4096; e->c = 0; e->d = n - 1;',x) for v in V for x in ('e->d = n - 1; e->a = 4096; e->b = 4096; e->c = 0;','e->c = 0; e->d = n - 1; e->a = 4096; e->b = 4096;','e->c = 0; e->a = 4096; e->b = 4096; e->d = n - 1;','e->a = 4096; e->b = 4096; e->d = n - 1; e->c = 0;')]
try2('00aa0cf8',V,400)
