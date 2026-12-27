from rf1 import *
import re
h='''#include "wkc2.h"
extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(PT); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }
struct Ls { u32 z[6]; void* m_24; };
struct Sb { Ls l; u32 z28; void* m_32; bool m_36; void* m_40; u32 m_44; u32 m_48, m_52; void* m_56; void r1() { if (m_32 && !m_36) fn_00bcdc40(m_32); } void r2() { if (m_32) { fn_0105ad68(m_32); if (!m_36) fn_00bcdc40(m_32); } } void r3() { if (m_56) fn_00b78b70(g_01551ac4, m_56); } EN };
'''
e0=open(S+'/keep/qz_00b2ea18.cpp').read(); en=re.search(r'void en\(\) \{.*?\}',e0).group(0); h=h.replace('EN',en)
V=[]
B='if (b->m_48 == 2) b->r2(); else if (b->m_48 > 2) b->r3(); else if (b->m_48 == 1) b->r1(); else { TW b->en(); return; } CC b->en();'.replace('TW',TW)
for pt,ar in (('Ls*','&H->l'),('Ls&','H->l'),('u32*','H->l.z'),('u32&','H->l.z[0]'),('Sb&','*H'),('Ls*','(Ls*)H')):
  hh=h.replace('extern "C"','struct Ls; struct Sb;\nextern "C"',1).replace('PT',pt)
  for H,pre in (('b',''),('h','Sb* h = b; '),('b','Sb& q = *b; ')):
    V.append(hh+'void f(Sb* b) { '+pre+B.replace('CC','fn_00b31fa8(%s);'%ar.replace('H',H))+' }\n// as ._Z1fP2Sb 00b2ea18\n')
  V.append(hh+'static inline void sf(Sb* b) { '+B.replace('CC','fn_00b31fa8(%s);'%ar.replace('H','b'))+' }\nvoid f(Sb* b) { sf(b); }\n// as ._Z1fP2Sb 00b2ea18\n')
  V.append(hh+'static inline void cl(Sb* b) { '+'fn_00b31fa8(%s);'%ar.replace('H','b')+' }\nvoid f(Sb* b) { '+B.replace('CC','cl(b);')+' }\n// as ._Z1fP2Sb 00b2ea18\n')
r,D=bat.score('00b2ea18',V,fl=['-O2']); print(r); try2('00b2ea18',V)
