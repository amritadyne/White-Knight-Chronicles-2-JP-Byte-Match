from rf1 import *
import re
s=open(S+'/keep/qz_00b2e754.cpp').read(); s=re.sub(r'static Gm g_01550498_ = \{1\};','\nGm g_01550498_;\n',s)
i=s.index('if (fn_00b31d50(b))'); j=s.index(' }\n// as'); V=[]
T='if (fn_00b31d50(b)) TW '.replace('TW',TW)
for bd in ('o->a = b->m_40; u32 w = b->m_32, v = b->m_44, t = b->m_48; o->b = w; o->d = v; o->c = v; o->e = t; b->m_52 = 1; if (t == 2) o->d = v | 0x80000000;',
 'u32 a = b->m_40, w = b->m_32, v = b->m_44, t = b->m_48; b->m_52 = 1; o->a = a; o->b = w; o->d = v; o->c = v; o->e = t; if (t == 2) o->d = v | 0x80000000;',
 'b->gt(o); if (o->e == 2) o->d = o->d | 0x80000000;','b->gt(o); if (o->e == 2) o->d |= 0x80000000; ','b->g2(o); if (o->e == 2) o->d |= 0x80000000;','b->m_52 = 1; o->a = b->m_40; o->b = b->m_32; o->d = b->m_44; o->c = o->d; o->e = b->m_48; if (o->e == 2) o->d |= 0x80000000;','o->a = b->m_40; o->b = b->m_32; o->c = b->m_44; o->d = o->c; o->e = b->m_48; b->m_52 = true; if (o->e == 2) o->d = o->c | 0x80000000;'):
 for u in (0,1):
  y=s[:i]+T+bd+s[j:]; y=y.replace(' struct Ou { u32 a, b, c, d, e; };','').replace('struct Sb {','struct Ou { u32 a, b, c, d, e; };\nstruct Sb { void gt(Ou* o) { u32 a = m_40, w = m_32, v = m_44, t = m_48; m_52 = 1; o->a = a; o->b = w; o->d = v; o->c = v; o->e = t; } void g2(Ou* o) { o->a = m_40; o->b = m_32; o->d = o->c = m_44; o->e = m_48; m_52 = 1; }',1)
  if u: y=y.replace('struct Ou { u32 a, b, c, d, e; }','struct Ou { int a, b, c, d, e; }')
  V.append(y)
g3('00b2e754',V)
