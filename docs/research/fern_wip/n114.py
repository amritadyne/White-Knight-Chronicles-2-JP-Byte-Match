import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
s=rd('hk3_00f8b850').replace('00f8b850','00f8c2b8').replace('m_32, m_36;','m_32, m_36, m_40;'); J=[]
i=s.index('void f_00f8c2b8('); b=s[i:]
for l2 in ('for (u32 i = 0; i < m2; i++) { if (q[i] == 0) c.m_40++; }','for (u32 i = 0; i < m2; i++) if (!q[i]) c.m_40 = c.m_40 + 1;'):
  for z in (0,1):
    y=b.replace('const u16* p, u32 n, Co','const u16* p, const u16* q, u32 n, u32 m2, Co')
    y=re.sub(r'\}\s*$','c.m_40 = 0; '+l2+' }\n',y)
    J.append((s[:i]+y,(l2,z)))
sy='_Z10f_00f8c2b8PKtS0_jjR11Co_00f8c2b8'; keep('00f8c2b8',sy,'hk3',run('00f8c2b8',sy,J,HF),J)
s=rd('unk_00fd5914_ctor').replace('00fd5914','00fd54ac'); i=s.index('struct unk_00fd54ac {'); J=[]
for b in ('hkArray<double>& q = a; k = max2(k, 2); q.setSize(k); int* p = (int*)q.d; p[1] = 0; p[0] = 0x7fffffff; ((int*)q.d)[0] = 0x7fffffff; ((int*)q.d)[2] = 0x7fffffff;','k = max2(k, 2); a.setSize(k); int* p = (int*)a.d; p[1] = 0; p[0] = 0x7fffffff; ((int*)a.d)[0] = 0x7fffffff; ((int*)a.d)[2] = 0x7fffffff;','int m = max2(k, 2); a.setSize(m); int* p = (int*)a.d; p[0] = 0x7fffffff; p[1] = 0; ((int*)a.d)[0] = 0x7fffffff; ((int*)a.d)[2] = 0x7fffffff;'):
  J.append((s[:i]+'struct unk_00fd54ac { hkArray<double> a; void i(int k); };\nvoid unk_00fd54ac::i(int k) { %s }\n'%b,b[:30]))
  J.append((J[-1][0].replace('max2(T a, T b)','max2(const T& a, const T& b)'),b[:30]+'r'))
sy='_ZN12unk_00fd54ac1iEi'; keep('00fd54ac',sy,'hk3',run('00fd54ac',sy,J,HF),J)
s=rd('o3_00c809c0'); 
for a,sf in (('00c7c184','D1'),('00c7b228','D0')):
  x=s.replace('00c809c0',a); i=x.index('struct T_%s :'%a); l=x[i:x.index('\n',i)]
  J=[]
  for k in range(4):
    M=l.replace('T_'+a,'M_'+a).replace('virtual ~M_%s();'%a,'virtual ~M_%s() {}'%a)
    if k&1: M=M.replace('void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); }','')
    T='struct T_%s : M_%s { virtual ~T_%s(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };\nT_%s::~T_%s() {}\n'%(a,a,a,a,a)
    if k&2: T='struct N_%s : M_%s { virtual ~N_%s() {} };\n'%(a,a,a)+T.replace(': M_',': N_')
    J.append((x[:i]+M+'\n'+T,k))
  for f in ('-O3','-O2'):
    sy='_ZN10T_%s%sEv'%(a,sf); R=run(a,sy,J,[f]); 
    if R[0][0]==0: keep(a,sy,'o3' if f=='-O3' else 'u2',R,J); break
s=rd('auto_010285c0_dtor') if 0 else None
for a,sf in (('00c648d8','D1'),('00c64960','D0')):
  J=[]
  for (fa,fb) in (('fn_00bcdc40','fn_00bc8190'),('fn_00bc8190','fn_00bcdc40')):
    for c in ('if (d > 0) FA((void*)t); else if (d < 0) FB;','if (0 < d) FA((void*)t); else if (d < 0) FB;','if (d > 0) FA((void*)t); else if (d != 0) FB;'):
      for th in ('',' throw()'):
        for lv in (0,1):
          h='#include "wkc2.h"\nextern "C" { void %s(void*)%s; } void operator delete[](void* p) throw() __asm__("%s"); \n'%(fa,th,fb)
          h+='struct R_%s { static void operator delete(void* p) __asm__("fn_01056974"); virtual ~R_%s() {} };\n'%(a,a)
          if lv: h+='struct Q_%s : R_%s { virtual ~Q_%s() {} };\n'%(a,a,a)
          h+='struct T_%s : %s_%s { u32 a; short* t; u32 b, e; int d; virtual ~T_%s(); };\nT_%s::~T_%s() { %s }\n'%(a,'Q' if lv else 'R',a,a,a,a,c.replace('FA',fa).replace('FB','delete[] t'))
          J.append((h,(fa,c[:12],th,lv)))
  sy='_ZN10T_%s%sEv'%(a,sf); keep(a,sy,'u2',run(a,sy,J,['-O2']),J)
