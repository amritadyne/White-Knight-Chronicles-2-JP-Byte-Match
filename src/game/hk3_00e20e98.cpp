// createPhantom and the order of the six sides follow hkpBroadPhaseBorder in the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
typedef vector float V4;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* TM;
struct V { union { V4 q; float f[4]; }; V() {} V(const V& o) { q = o.q; } void st(float x, float y, float z) { V t(x, y, z); q = t.q; } V(float x, float y, float z) { f[0] = x; f[1] = y; f[2] = z; f[3] = 0; } V& operator=(const V& o) { q = o.q; return *this; } const float& operator()(int i) const { return ((const float*)(u32)&q)[i]; } };
struct RO { virtual ~RO(); virtual void v2(); u16 ms, rc; RO() : rc(1) {} void ar() const __asm__("fn_00c91ca4"); void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 49); c->ms = n; return c; } void operator delete(void*); };
struct Bb { V a, b; Bb() {} Bb(const V& x, const V& y) : a(x), b(y) {} };
struct L1 { virtual void a0(); virtual ~L1(); virtual void a1(); };
struct L2 { virtual void a0(); virtual ~L2(); virtual void a1(); };
struct L3 { virtual void a0(); virtual ~L3(); virtual void a1(); };
struct Ph : RO { u8 z[32]; s8 ty; u8 z1[167]; Ph(const Bb& b, u32 f) __asm__("fn_00e00498"); void al(L2* l) __asm__("fn_00e01a24"); };
struct W { u8 z[816]; V mn, mx; void ad(L1* l) __asm__("fn_00e05f04"); void ap(L3* l) __asm__("fn_00e06260"); void ah(Ph* p) __asm__("fn_00e0bed8"); };
struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar(); };
struct BB : RO, L1, L2, L3 { W* w; Ph* ph[6]; int ty; bool pp; Ar a;
  BB(W* w_, int t, bool p); virtual ~BB(); virtual void b0(); virtual void b1(); virtual void b2(); virtual void b3(); virtual void b4(); virtual void b5(); virtual void b6(); };
static inline void mkk(W* x, const Bb& b, L2* l, Ph** o, int i) { Ph* p = new Ph(b, 0); p->ty = 3; p->al(l); o[i] = p; x->ah(p); }
static inline void mkk2(W* x, const Bb& b, L2* l, Ph*& o) { Ph* p = new Ph(b, 0); p->ty = 3; p->al(l); o = p; x->ah(p); }
static inline Ph* mkk3(const Bb& b, L2* l) { Ph* p = new Ph(b, 0); p->ty = 3; p->al(l); return p; }
BB::BB(W* w_, int t, bool p) { ty = t; w = w_; pp = p; ar(); w->ad(this); w->ap(this);
  Bb b; V m = w->mn; V M = w->mx;
  { V p(M(0), m(1), m(2)); b.a = p; V q(M(0), M(1), M(2)); b.b = q; { Ph* p = new Ph(b, 0); p->ty = 3; p->al(this); ph[0] = p; w_->ah(p); } }
  { V p(m(0), m(1), m(2)); b.a = p; V q(m(0), M(1), M(2)); b.b = q; { Ph* p = new Ph(b, 0); p->ty = 3; p->al(this); ph[1] = p; w_->ah(p); } }
  { V p(m(0), M(1), m(2)); b.a = p; V q(M(0), M(1), M(2)); b.b = q; { Ph* p = new Ph(b, 0); p->ty = 3; p->al(this); ph[2] = p; w_->ah(p); } }
  { V p(m(0), m(1), m(2)); b.a = p; V q(M(0), m(1), M(2)); b.b = q; { Ph* p = new Ph(b, 0); p->ty = 3; p->al(this); ph[3] = p; w_->ah(p); } }
  { V p(m(0), m(1), M(2)); b.a = p; V q(M(0), M(1), M(2)); b.b = q; { Ph* p = new Ph(b, 0); p->ty = 3; p->al(this); ph[4] = p; w_->ah(p); } }
  { V p(m(0), m(1), m(2)); b.a = p; V q(M(0), M(1), m(2)); b.b = q; { Ph* p = new Ph(b, 0); p->ty = 3; p->al(this); ph[5] = p; w_->ah(p); } } }
// as ._ZN2BBC2EP1Wib 00e20e98
// as ._ZN2BBC1EP1Wib 00e2147c
