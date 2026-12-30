#include "wkc2.h"
typedef vector float V4;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_01057264"); void dc(void* p, int n, int c) __asm__("fn_01057194"); };
extern __thread hkThreadMemory* TM;
extern "C" void* fn_00b90ec8(void*, const void*, int);
struct RO { virtual void v0(); virtual void v1(); u16 ms, rc; RO() : rc(1) {} void ar() const __asm__("fn_01057274"); void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 11); c->ms = n; return c; } };
struct Ent;
struct Act : RO { void* w; void* isl; u32 ud; const char* nm; void sw(void* q) { w = q; } void nl() { w = 0; isl = 0; } };
struct Un : Act { Ent* e; Un(Ent* x, u32 u) __asm__("fn_01013c38"); };
template<class T> static inline void cpy(T* a, const T* b, int k) { for (int i = 0; i < k; i++) a[i] = b[i]; }
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} int cp() const { return c & 0x3fffffff; }
  Ar& operator=(const Ar& o) { if (cp() < o.n) { if (c >= 0) TM->dc(d, cp() * sizeof(T), 24); d = (T*)TM->ac(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } const int k = o.n; n = k; cpy(d, o.d, k); return *this; } };
struct Ax { float f0, f1, f2, f3, f4, f5, f6, f7, g; Ax() { f0 = 0; f1 = 0; f2 = 0; f3 = 0; f4 = 0; f5 = 0; f6 = 0; f7 = 0; g = 0; } };
struct A2 { Ax a, b; };
struct Vq { V4 v; Vq& operator=(const Vq& o) { v = o.v; return *this; } };
struct Cp { V4 p, n; Cp& operator=(const Cp& o) { p = o.p; n = o.n; return *this; } };
struct Wi { Cp a; float cf; void* cb; u32 ks[8]; Vq x, y; float h; Vq p, q, r, s; float t0, t1, t2, t3, t4, t5; };
struct Rr { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual Rr* cl() const; virtual void v5(); virtual void v6(); virtual void v7(); };
struct Wc : RO { virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual Wc* cl(Ent* k, const void* ph) const; bool au; };
struct Dv : RO { virtual void v2(); virtual void v3(); virtual Dv* cl() const; };
struct Ve : Un { RO *da, *di, *st, *en, *tr, *br, *su, *ae; Wc* wc; RO* tm; RO* vd; Ar<Wi> wi; A2 fs; Dv* ds; Ar<bool> fx; float t0; bool rv; float tq, rp, ms_; Ar<float> sa; bool ir; s8 cg; bool dl; float cd;
  virtual void v0(); Ve(Ent* x) : Un(x, 0) { da = 0; di = 0; st = 0; en = 0; tr = 0; br = 0; su = 0; ae = 0; wc = 0; tm = 0; vd = 0; ds = 0; }
  Ve* cl(const Ar<Ent*>& es, const void* ph) const __asm__("xg"); };
Ve* Ve::cl(const Ar<Ent*>& es, const void* ph) const { Ent* x = es.d[0]; Ve* v = new Ve(x); *v = *this; v->nl(); v->e = x; v->wc = wc->cl(x, ph); v->wc->au = true; v->ds = ds->cl();
  v->da->ar(); v->di->ar(); v->st->ar(); v->en->ar(); v->tr->ar(); v->br->ar(); v->su->ar(); v->ae->ar(); v->vd->ar(); if (tm) v->tm->ar(); return v; }
// as .xg 00f4a8c0
