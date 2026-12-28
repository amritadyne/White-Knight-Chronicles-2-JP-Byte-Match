import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00b98bf8'; J=[]
H='#include "wkc2.h"\n#include <stdarg.h>\n'
H='#include "wkc2.h"\ntypedef __builtin_va_list va_list;\n'
for rr in ('int r = fn_00b99124(','int r; r = fn_00b99124('):
  for g in ('extern int g_014350e8[];','struct F { int z[4]; }; extern F g_014350e8[];'):
    for th in ('',):
      J.append((H+g+'\nextern "C" { void fn_00b976b0(void*); void fn_00b97634(void*); int fn_00b98c88(int, int, int); int fn_00b99124(int (*)(int, int, int), void*, const u16*, va_list); }\nextern "C" int fn_00b98bf8(const u16* f, ...) { va_list ap; fn_00b976b0(&g_014350e8[0]); __builtin_va_start(ap, f); %s&fn_00b98c88, &g_014350e8[0], f, ap); __builtin_va_end(ap); fn_00b97634(&g_014350e8[0]); return r; }\n'%rr,(rr,g)))
      J.append((J[-1][0].replace('fn_00b976b0(&g_014350e8[0]); __builtin_va_start(ap, f);','__builtin_va_start(ap, f); fn_00b976b0(&g_014350e8[0]);'),(rr,g,'va first')))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
a='00b98af0'; K=[(j[0].replace('fn_00b98bf8(const u16* f,','fn_00b98af0(void* s, const u16* f,').replace('fn_00b98c88(','fn_00b98b88(').replace('&fn_00b98c88, &g_014350e8[0]','&fn_00b98b88, s'),j[1]) for j in J]
R=run(a,'fn_'+a,K,['-O2']); keep(a,'fn_'+a,'u2',R,K)
a='00c4d878'; J=[]
for n in range(3):
 for rd_ in ('{}',):
  for v in (0,1):
   J.append(('#include "wkc2.h"\nextern "C" { void fn_0097fcf8(void*)%s; void fn_0097fc90(void*)%s; void fn_0097fbd4(void*)%s; }\nstruct R { static void operator delete(void* p) __asm__("fn_00bc8190"); virtual ~R() { fn_0097fbd4(this); } }; struct A : R { virtual ~A() { fn_0097fc90(this); } }; struct T_%s : A { virtual ~T_%s(); }; T_%s::~T_%s() { fn_0097fcf8(this); }\n'%((' throw()',)*3+(a,)*4),v))
sy='_ZN10T_%sD0Ev'%a; R=run(a,sy,J[:1],['-O2']); keep(a,sy,'u2',R,J[:1])
a='00b26048'; s=rd('sg_00b25fc0').replace('00b25fc0',a); i=s.index('void f_'+a); J=[]
for q in ('bool','int','u32'):
  for fm in ('m_8.pos(i)','m_8.p2(i)','m_8.p3(i)','m_8.at2(i) ? m_8.at2(i)->a > 0 : 0'):
    y=s[:i]+'%s f_%s(Ob_%s* p, u32 i) { return p->%s; }\n'%(q,a,a,fm)
    y=y.replace('bool pos(u32 i)','int p2(u32 i) { int r = 0; u32 b = fn_00b2efc0(this); Tn_%s* t = (Tn_%s*)(b + m_4); if (t->m_0 > i) r = ((T20_%s*)(b + t->m_4))[i].a > 0; return r; } bool p3(u32 i) { u32 b = fn_00b2efc0(this); Tn_%s* t = (Tn_%s*)(b + m_4); if (t->m_0 > i) return ((T20_%s*)(b + t->m_4))[i].a > 0; return false; } bool pos(u32 i)'%((a,)*6))
    J.append((y,(q,fm)))
sy='_Z10f_%sP11Ob_%sj'%(a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00a7b280'; J=[]
for lp in ('while (u32 q = p->m_16) ;',):pass
B=['if (p->m_0 != 0x300) return p->m_16; for (N* q = (N*)p->m_16; q; q = (N*)q->m_12) { u32 r = fn_00a7b280(q); if (r) return r; } return 0;',
'if (p->m_0 == 0x300) { N* q = (N*)p->m_16; while (q) { u32 r = fn_00a7b280(q); if (r) return r; q = (N*)q->m_12; } return 0; } return p->m_16;',
'if (p->m_0 == 0x300) { for (N* q = (N*)p->m_16; q; q = (N*)q->m_12) { u32 r = fn_00a7b280(q); if (r) return r; } return 0; } return p->m_16;']
for b in B:
  for t in ('u32','N*'):
    J.append(('#include "wkc2.h"\nstruct N { u16 m_0; u32 z[2]; TT m_12; TT m_16; }; extern "C" TT fn_00a7b280(N* p) { %s }\n'.replace('TT',t)%b.replace('u32 r',t+' r'),(t,b)))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
