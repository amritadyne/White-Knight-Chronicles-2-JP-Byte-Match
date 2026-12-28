// flags: -O2 -fno-exceptions
#include "wkc2.h"
// A pool made of a base array of 112-byte records and six parallel arrays, allocated from the creator's heap.
struct K { char* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };
struct Rec { char c[112]; };
extern "C" void* fn_0002b9a0(K, u32, int);
struct Cfg { int tag; u32 z; void* w; u16 n; bool ext; };
struct Pb { virtual void v0(); virtual void v1(); virtual void v2(); virtual void destroy(); void* ff; void* cnt; int tag; Rec* a; void* w;
  int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0); if (!a) return 0; } tag = c->tag; ff = 0; cnt = (void*)(u32)c->n; w = (void*)c->w; return 1; } };
struct V4 { union { __vector float v; u32 w[4]; }; V4() {} V4(const V4& o) : v(o.v) {} }; struct Cf { V4 p, q; Cf() { p.w[0] = 0; p.w[1] = 0; p.w[2] = 0; p.w[3] = 0; q.w[0] = 0; q.w[1] = 0; q.w[2] = 0; q.w[3] = 0; } };
extern "C" { void* fn_0002baf8(u32, K); void fn_00bc4260(void*, Cf*, void*); void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3c90(void*, void*); }
static inline Cf zr() { Cf t; return t; }
extern "C" void ct(void*, Cf*, void*) __asm__("fn_00bc4260");
struct Ob { char z[208]; Ob(const Cf&, void*) __asm__("fn_00bc4260"); static Ob* mk(Cf z, void* w) { return new (10) Ob(z, w); } static void* operator new(__SIZE_TYPE__ n, int t) throw() { return fn_0002baf8(n, K(t)); } static void operator delete(void*, int) { } };
struct P : Pb { bool hh() { return !(b_ || c_); } bool hr() const { const P* t = this; return !(t->b_ || t->c_); } Ob* a_; char* b_; char* c_; bool he() const { return !(b_ || c_); } };
static inline bool he3(P* t) { return !(t->b_ || t->c_); }
#define KILL ((void (*)(long long))((void**)*(void**)p)[3])(h)
extern "C" int fn_00bde764(P* q, const Cfg* c) {
  P* p = q; P* p2 = p; long long h = (u32)p;
  if (p->Pb::init(c) && he3(p)) {
    Cf y; Cf z = y; void* w = (void*)c->w; void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); p->a_ = (Ob*)m; if (!p->a_) { ((void (*)(long long))((void**)*(void**)p)[3])((long long)h); return 0; }
    p->b_ = (char*)fn_0002b9a0(K(c->tag), c->n * 48 & ~15, 0); if (!p->b_) { ((void (*)(long long))((void**)*(void**)p)[3])((long long)h); return 0; }
    p->c_ = (char*)fn_0002b9a0(K(c->tag), c->n * 48 & ~15, 0); if (!p->c_) { ((int (*)(long long))((void**)*(void**)p)[3])((long long)h); return 0; }
    fn_00bc3a20(fn_00096b70()); fn_00bc3c90(fn_00096b70(), p->a_); fn_00bc3a40(fn_00096b70());
    return 1;
  }
  return 0;
}
