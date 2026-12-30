#include "wkc2.h"
extern "C" int fn_00cd9adc(int n);
struct K; struct RO { u32 vt; u16 ms, rc; };
struct Co { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void ob(const char* n, const void* p, const K* k = 0); virtual void v5(); virtual void ck(int f, const char* n, const void* p, int u, int a); virtual void bg(const char* n); virtual void en();
  void rc(const char* n, const RO* o) { if (o->ms & 0x7fff) ob(n, o); } };
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } };
template<class T> struct As { T* d; u16 n; u16 c; int cp() const { return c & 0x3fff; } };
struct CD : RO {}; struct CI : RO { u32 o; CD* da; };
struct Cm { CI* c; u32 a[11]; }; struct Ob {};
struct En { u8 z[168]; As<Cm> ma; Ar<Ob*> sl; Ar<char> rt; };
struct Wd { u8 z[116]; const void* ci; };
struct Tk { void s1(Co* c) const __asm__("fn_00e7a718"); void s2(const void* i, Co* c) const __asm__("fn_00e7a900"); };
struct Is { u8 z[24]; Wd* w; u8 z1[28]; Ar<Ob*> ac; u32 y; Ar<En*> en; Tk tk; };
template<class T> static inline void ay(Co* c, const char* n, const Ar<T>& a) { if (a.c >= 0) { const int k = fn_00cd9adc(a.cp() * sizeof(T)); c->ck(3, n, a.d, a.n * sizeof(T), k); } }
template<class T> static inline void as(Co* c, const char* n, const As<T>& a) { if ((s16)a.c >= 0) { c->ck(3, n, a.d, a.n * sizeof(T), a.cp() * sizeof(T)); } }
extern "C" void xg(const Is* w, Co* c);
void xg(const Is* w, Co* c) {
  { const Ar<En*>& a = w->en; ay(c, "EntityPtrs", a); for (int i = 0; i < a.n; i++) { En* e = a.d[i]; c->ob("Entity", e); c->bg("Constraints"); const As<Cm>& m = e->ma; as(c, "ConMstPtr", m); ay(c, "ConSlvPtr", e->sl);
    for (int j = 0; j < m.n; j++) { c->rc("ConInstance", m.d[j].c); c->rc("ConData", m.d[j].c->da); }
    ay(c, "Runtime", e->rt); c->en(); } }
  { const Ar<Ob*>& a = w->ac; ay(c, "ActionPtrs", a); for (int i = 0; i < a.n; i++) c->ob("Actions", a.d[i]); }
  w->tk.s1(c); c->bg("CollAgents"); w->tk.s2(w->w->ci, c); c->en(); }
// as .xg 00e70620
