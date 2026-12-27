from rp1 import *
import itertools
s=open('/home/user/land/src/game/o3_00b38cf4.cpp').read().replace('_00b38cf4','')
H=s[:s.index('u32 f(Sp* p)')]+'extern "C" void fn_00b3970c(void*, void*, int);\n#define TR __asm__ volatile ("tw 31,1,1");\n'
V=[]
B='struct Jb { bool a, b; char z[110]; }; struct Pj { bool m_0, m_1, m_2; u32 m_4, m_8, m_12; u32 w[6]; Sp m_40; char g[256 - sizeof(Sp) - 40 + 0]; char h[92]; u32 m_348; };\n'
G=[]
for e1 in ('if (p->m_1 || p->m_4) TR','if (!(p->m_1 == 0 && p->m_4 == 0)) TR'):
 for lp in ('for (u32 i = 0; i < p->m_348; i++) { Jb* j = (Jb*)p->m_40.get(); X fn_00b3970c((char*)p + 96, j, 112); }','for (u32 i = 0; i < p->m_348; i++) p->put((Jb*)p->m_40.get());','for (u32 i = 0; i < p->m_348; i++) { Jb* j = new ((void*)p->m_40.get()) Jb; fn_00b3970c((char*)p + 96, j, 112); }'):
  for X in ('j->a = 0; j->b = 1;','j->b = 1; j->a = 0;'):
   for sg in ('Pj* p','volatile Pj* p_c','const Pj* p_c'):
    h=B.replace('char z[110]; }','char z[110]; Jb() : a(0), b(1) {} }').replace('u32 m_348; }','u32 m_348; void put(Jb* j) { %s fn_00b3970c((char*)this + 96, j, 112); } }'%X)
    b='if (!p->m_0) TR '+e1+' '+e1.replace('m_1','m_2').replace('m_4','m_12')+' '+lp.replace('X',X)+' p->m_0 = 0;'
    V.append(H+'inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n'+h+'void f(%s) { %s%s }\n// as ._Z1fP%s2Pj 00b3dc60\n'%(sg,'Pj* p = (Pj*)p_c; ' if '_c' in sg else '',b,'V' if 'vol' in sg else 'K' if 'const' in sg else ''))
go('00b3dc60',V)
