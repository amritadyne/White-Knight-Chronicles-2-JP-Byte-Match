from hv1 import *; from cds import *
from hx1 import AS
t=H('01057264','01057194','010572f4','010571c4',27).replace('int cap() const',AS)+'''
struct V3 { hkV a, b, c; }; struct A1 { u16 a, b; V3 t; }; struct B1 { u16 a, b, c, d; V3 t, s; };
struct In { void* m_0; int m_4; Ar<A1> m_8; Ar<B1> m_20; Ar<u16> m_32; hkBool m_44; In() : m_0(0), m_4(0) {} };
struct Sd : RO { In m_8; Sd(const In& i); virtual ~Sd(); };
Sd::Sd(const In& i) { m_8.m_44 = true; m_8 = i; }
// as ._ZN2SdC1ERK2In 00f6ed18
'''
V=perms()+[('i',('m_4(0) {}','m_4(0), m_44(true) {}'),(' m_8.m_44 = true;','')),('b',('m_0(0), m_4(0) {}','{ m_0 = 0; m_4 = 0; m_44 = true; }'),(' : { m_0',' { m_0'),(' m_8.m_44 = true;',''))]
u=H()+'''
struct Et { u32 m_0; }; struct Sl { Et* e; int nx; }; struct KV { u32 k, v; };
struct Mp { KV* d; int n; int hm; int get(u32 k, u32 def) const __asm__("fn_00cb88d8"); int fnd(u32 k) const __asm__("fn_00cb8954"); void ins(u32 k, u32 v) __asm__("fn_00cb92e4"); void sv(int i, int v) { d[i].v = v; } int gv(int i) const { return d[i].v; } };
struct MM { Ar<Sl> m_0; Mp m_12; int m_24; 
 int al() { int k; if (m_24 == -1) { k = m_0.n; m_0.ex(); } else { k = m_24; m_24 = m_0[k].nx; } return k; }
 void add(u32 k, Et* e) { const int f = m_12.get(k, -1); const int i = al(); m_0[i].e = e; m_0[i].nx = f; m_12.ins(k, i); }
 void rem(int i, u32 k) { const int x = m_0[i].nx; int f; if (x != -1) { m_0[i] = m_0[x]; f = x; } else { const int it = m_12.fnd(k); const int j = m_12.gv(it); if (i == j) { m_12.sv(it, x); f = i; } else { const int y = m_0[j].nx; if (i == y) { m_0[j].nx = x; f = i; } else { m_12.sv(it, y); m_0[i] = m_0[j]; f = j; } } } m_0[f].nx = m_24; m_24 = f; } };
struct Ow { char p[20]; MM m_20; void st(u32 k, Et* e); };
void Ow::st(u32 k, Et* e) { const u32 o = e->m_0; if (o) { for (int i = m_20.m_12.get(o, -1); i != -1; i = m_20.m_0[i].nx) if (m_20.m_0[i].e == e) { if (o == k) return; m_20.rem(i, o); break; } }
  if (k) m_20.add(k, e); e->m_0 = k; }
// as ._ZN2Ow2stEjP2Et 00cdb170
'''
if __name__=='__main__': go('00f6ed18',t,V,m=40); go('00cdb170',u,[('ex2',('m_0.ex();','m_0.ex2();'))],m=60)
