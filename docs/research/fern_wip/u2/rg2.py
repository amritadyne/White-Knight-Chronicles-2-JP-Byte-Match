from rf1 import *
V=[]
GM='struct Sb { u32 z[8]; u32 m_32; u8 m_36; u32 m_40, m_44, m_48; bool m_52; u32 m_56; }; struct Gm { u32 rw; Sb b[31]; u64 m[3]; };'
for bd in ('if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW b->m_52 = 1; o->a = b->m_40; o->b = b->m_32; o->d = o->c = b->m_44; o->e = b->m_48; if (b->m_48 == 2) o->d = b->m_44 | 0x80000000;',
 'if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW u32 t = b->m_48, v = b->m_44, w = b->m_32; o->a = b->m_40; b->m_52 = 1; o->b = w; o->d = v; o->c = v; o->e = t; if (t == 2) o->d = v | 0x80000000;',
 'if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW o->a = b->m_40; o->b = b->m_32; u32 v = b->m_44; o->d = v; o->c = v; u32 t = b->m_48; o->e = t; if (t == 2) o->d = v | 0x80000000; b->m_52 = 1;'):
 for ga,ex in (('&g_01550498_.b[i]',''),('gb(g_01550498_, i)','static inline Sb* gb(Gm& g, u32 i) { return &g.b[i]; }'),('gc(i)','static inline Sb* gc(u32 i) { return g_01550498_.b + i; }')):
  for d in ('static Gm g_01550498_ = {1};',):
   V.append('#include "wkc2.h"\nextern "C" int fn_00b31d50(void*);\n'+GM+' struct Ou { u32 a, b, c, d, e; };\n'+d+ex+'\nvoid f(u32 i, Ou* o) { '+bd.replace('GA',ga).replace('TW',TW)+' }\n// as ._Z1fjP2Ou 00b2e754\n')
g3('00b2e754',V)
