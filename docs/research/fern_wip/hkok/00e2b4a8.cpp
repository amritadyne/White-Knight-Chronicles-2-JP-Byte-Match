// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Col; struct Hd { u32 id; s8 type; s8 off; void* own() const { return (char*)this + off; } };
struct Pt { virtual ~Pt(); virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void add(Col* c); }; struct Col { const void* s; u32 k; const void* m; const void* p; s8 off; s8 pd[3]; Hd bp; void* own() const { return (char*)this + off; } };
struct Pair { Hd* a; Hd* b; };
static inline Pt* gp(Hd* h) { Col* c = static_cast<Col*>(h->own()); if (h->type == 2) return static_cast<Pt*>(c->own()); return 0; }
void f(void* t, Pair& p) { if (p.a->type == 2) { gp(p.a)->add(static_cast<Col*>(p.b->own())); } if (p.b->type == 2) { gp(p.b)->add(static_cast<Col*>(p.a->own())); } }
// as ._Z1fPvR4Pair 00e2b4a8
