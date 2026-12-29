import sys,re,os
from so import solve
w=sys.argv[1]
t='''extern "C" void fn_00c86620(void* a, int n); struct Mq { struct E { const void* k; u32 v; }; E* d; int n, h; int g(const void* k, u32 d) const __asm__("fn_00cb88d8"); void in(const void* k, u32 v) __asm__("fn_00cb92e4"); int fk(const void* k) const __asm__("fn_00cb8954"); }; struct Lk { void** p; int nx; };
struct Mb { Ar<Lk> a; Mq m; int fr; inline Lk& at(int i) { return *(Lk*)((u32)a.d + i * 8); } inline Lk& operator[](int i) { return a.d[i]; }
 inline void rl(int f) { a.d[f].nx = fr; fr = f; }
 inline void rm(const void* o, int r) { int f; Lk& w = a.d[r]; const int n = w.nx; if (n != -1) { a.d[r] = a.d[n]; f = n; } else { <EE> const int v = e.v; if (r == v) { e.v = n; f = r; } else { if (r == a.d[v].nx) { a.d[v].nx = n; f = r; } else { e.v = a.d[v].nx; a.d[r].p = a.d[v].p; f = v; } } } rl(f); } };
static inline bool sm(void** a, void** b) { return a == b; }
struct Mm : Mb { inline bool se(void** <CQ>q_, const void* o, void* k) { <G> <LP> return true; }
 inline void ad(const void* k, void** p) { const int h = m.g(k, (u32)-1); <FT> f = fr; if (f == -1) { f = a.n; <AD> } else fr = a.d[f].nx; Lk& l = a.d[f]; <LS> m.in(k, f); } };
struct Wo { <WZ> Mm m_12; void f(void* k, void** p) __asm__("xg"); }; void Wo::f(void* k, void** p) { <BD> *p = k; }'''
A={}
AT=lambda x:'at(%s)'%x
LP=[]
for x in ('a.d[r]','at(r)','(*this)[r]'):
  for z in ('rm(o, r)','{ Mb* const t = this; t->rm(o, r); }'):
    LP+=["while (r != -1) { if (%s.p == q_) { if (<KO>) return false; %s; break; } r = %s.nx; }"%(x,z,x),"while (r != -1) { Lk* const l = &%s; if (l->p == q_) { if (<KO>) return false; %s; break; } r = l->nx; }"%(x,z),"while (r != -1) { if (%s.p != q_) { r = %s.nx; continue; } if (<KO>) return false; %s; break; }"%(x,x,z)]
LP=[]
for z in ('rm(o, r)','{ Mb* const t = this; t->rm(o, r); }'):
  LP+=["if (r != -1) { Lk* l = &a.d[r]; for (;;) { if (l->p == q_) { if (<KO>) return false; %s; break; } r = l->nx; if (r == -1) break; l = &a.d[r]; } }"%z,"Lk* l; for (; r != -1; r = l->nx) { l = &a.d[r]; if (l->p == q_) { if (<KO>) return false; %s; break; } }"%z,"Lk* l; while (r != -1) { l = a.d + r; if (l->p != q_) { r = l->nx; continue; } if (<KO>) return false; %s; break; }"%z,"while (r != -1) { if (a.d[r].p == q_) { if (<KO>) return false; %s; break; } const Lk* const l = &a.d[r]; r = l->nx; }"%z]
A=dict(LP=LP,KO=['k == o','o == k'],AD=['Ar<Lk>& x = a; if (f == x.cap()) fn_00c86620(&x, sizeof(Lk)); x.n++;','if (f == a.cap()) fn_00c86620(&a, sizeof(Lk)); a.n++;'],EE=['Mq& mm = m; Mq::E& e = mm.d[mm.fk(o)];','Mq::E& e = m.d[m.fk(o)];','const int h = m.fk(o); Mq::E& e = m.d[h];'],CQ=['','const '],G=['int r = m.g(o, (u32)-1);'],FT=['int','u32'],LS=['l.nx = h; l.p = p;','l.p = p; l.nx = h;'],WZ=['u32 z[3];' if w=='2' else ''],
 BD=['void* const o = *p; if (o) { Mm& w = m_12; if (!w.se(p, o, k)) return; } if (k) { Mm& w = m_12; w.ad(k, p); }','if (*p && !m_12.se(p, *p, k)) return; if (k) m_12.ad(k, p);','void* const o = *p; if (o && !m_12.se(p, o, k)) return; if (k) m_12.ad(k, p);'])
solve({'2':'00cf2600','3':'00d16cb8'}[w],'xg',t,**A)
