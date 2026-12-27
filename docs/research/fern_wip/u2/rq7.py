from rp1 import *
import itertools
s=open('/home/user/land/src/game/o3_00b38cf4.cpp').read().replace('_00b38cf4','')
H=s[:s.index('u32 f(Sp* p)')]+'extern "C" void fn_00b3970c(void*, void*, int);\n#define TR __asm__ volatile ("tw 31,1,1");\nstatic inline void CK(bool b) { if (!b) TR }\n'
V=[];N=[]
B='struct Jb { bool a, b; char z[110]; }; struct Gg { char c[8]; void add(void* j, int n); void put(Jb* j) { j->a = 0; j->b = 1; fn_00b3970c(this, j, 112); } }; struct Pj { bool m_0, m_1, m_2; void* m_4; u32 m_8; void* m_12; u32 w[6]; Sp m_40; Gg m_96; char h[244]; u32 m_348; %s };\n'
E={'ck':'CK(p->m_0); CK(!p->m_1 && p->m_4 == 0); CK(!p->m_2 && p->m_12 == 0);','ck2':'CK(p->m_0); CK(!(p->m_1 || p->m_4)); CK(!(p->m_2 || p->m_12));','el':'if (p->m_0) ; else TR if (!p->m_1 && !p->m_4) ; else TR if (!p->m_2 && !p->m_12) ; else TR','not':'if (!p->m_0) TR if (!(!p->m_1 && !p->m_4)) TR if (!(!p->m_2 && !p->m_12)) TR','qq':'CK(p->m_0); CK(!p->q1()); CK(!p->q2());'}
L={'put':'for (u32 i = 0; i < p->m_348; i++) p->m_96.put((Jb*)p->m_40.get());','dir':'for (u32 i = 0; i < p->m_348; i++) { Jb* j = (Jb*)p->m_40.get(); j->a = 0; j->b = 1; fn_00b3970c(&p->m_96, j, 112); }','mth':'p->all();','mc':'p->allc();'}
M='bool q1() { return m_1 || m_4 != 0; } bool q2() { return m_2 || m_12 != 0; } void one() { Jb* j = (Jb*)m_40.get(); j->a = 0; j->b = 1; fn_00b3970c(&m_96, j, 112); } void all() { for (u32 i = 0; i < m_348; i++) one(); } void allc() volatile { Pj* t = (Pj*)this; for (u32 i = 0; i < t->m_348; i++) t->m_96.put((Jb*)t->m_40.get()); }'
L['one']='for (u32 i = 0; i < p->m_348; i++) p->one();'
for e in E:
 for l in L:
  for sg in ('Pj* p','volatile Pj* p_c'):
    b=E[e]+' '+L[l]+' p->m_0 = 0;'
    V.append(H+B%M+'void f(%s) { %s%s }\n// as ._Z1fP%s2Pj 00b3dc60\n'%(sg,'Pj* p = (Pj*)p_c; ' if '_c' in sg else '',b,'V' if 'vol' in sg else '')); N.append((e,l,sg[:3]))
go('00b3dc60',V)
