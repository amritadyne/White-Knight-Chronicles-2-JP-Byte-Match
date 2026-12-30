#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* TM;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Sh; struct Bd; struct In; struct Mgr; struct Ow;
struct Ct { virtual void v0(); virtual void v1(); virtual int nc() const; virtual u32 k0() const; virtual u32 k1(u32 k) const; virtual void v5(); virtual const Sh* gs(u32 k, char* b) const; };
struct Sh { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual const Ct* gc() const; u32 x4, x8; int ty; };
struct Bd { const Sh* s; u32 k; const void* m; const Bd* p; Bd(const Bd* q) : m(q->m), p(q) {} Bd(const Sh* a, u32 b, const Bd* q) : s(a), k(b), m(q->m), p(q) {} void set(const Sh* a, u32 b) { s = a; k = b; } };
struct Bf { char c[256]; } __attribute__((aligned(16)));
struct Fl { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual hkBool en(const In& i, const Bd& a, const Bd& b, const Ct& c, u32 k) const; };
struct Ag { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void cl(Ow& o); virtual void uf(const Bd& a, const Bd& b, const In& i, Ow& o); };
typedef Ag* (*Cf)(const Bd& a, const Bd& b, const In& i, Mgr* m);
struct Af { Cf c; u32 z[4]; };
struct Ds;
struct In { const Ds* d; u32 z[11]; const Fl* f; u32 y[7]; int pr; };
struct Ds { char z[416]; u8 t0[32][32]; u8 t1[32][32]; Af f[64]; Ag* nw(const Bd& a, const Bd& b, const In& i, Mgr* m) const { const int x = a.s->ty; const int y = b.s->ty; int t; if (i.pr) t = t1[x][y]; else t = t0[x][y]; Cf q = f[t].c; return q(a, b, i, m); } int gt0(int x, int y) const { return t0[x][y]; } int gt1(int x, int y) const { return t1[x][y]; } Cf gc(int t) const { return f[t].c; } };
static inline Ag* nwf(const Bd& a, const Bd& b, const In& i, Mgr* m) { return i.d->nw(a, b, i, m); }
struct En { u32 k; Ag* a; };
extern "C" void fn_00c86700(void*, int, int);
struct Ar { En* d; int n; int c; int cp() const { return c & 0x3fffffff; } void rsv(int k) { if (cp() < k) { const int z = cp() * 2; fn_00c86700(this, k < z ? z : k, 8); } } En& ex() { return d[n++]; } };
struct ArI : Ar { En i[4]; ArI() { d = i; n = 0; c = 0x80000004; } };
struct RO { virtual void w0(); u16 ms, rc; RO() : rc(1) {} void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 32); c->ms = n; return c; } };
struct Aa : RO { Mgr* m; Aa(Mgr* q) : m(q) {} };
struct La : Aa { virtual void w0(); ArI v; La(const Bd& a, const Bd& b, const In& i, Mgr* m); };
inline La::La(const Bd& a, const Bd& b, const In& i, Mgr* m) : Aa(m) {
  Bd nb(&b); const Ct* c = b.s->gc(); v.rsv(c->nc());
  for (u32 k = c->k0(); k != 0xffffffff; k = c->k1(k)) {
    char bf[256] __attribute__((aligned(16)));
    const Sh* s = c->gs(k, bf); nb.set(s, k);
    if (i.f->en(i, a, b, *c, k)) { En& e = v.ex(); e.a = nwf(nb, a, i, m); e.k = k; }
  }
}
struct Sy : La { virtual void w0(); Sy(const Bd& a, const Bd& b, const In& i, Mgr* m) : La(b, a, i, m) {} };
struct Sz : Sy { virtual void w0(); Sz(const Bd& a, const Bd& b, const In& i, Mgr* m) : Sy(b, a, i, m) {} };
void* xg(const Bd& a, const Bd& b, const In& i, Mgr* m) __asm__("xg");
void* xg(const Bd& a, const Bd& b, const In& i, Mgr* m) { return new La(b, a, i, m); }
// as .xg 00db564c
