// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Col_00e2b108; struct Hd_00e2b108 { u32 id; s8 type; s8 off; void* own() const { return (char*)this + off; } };
struct Pt_00e2b108 { virtual ~Pt_00e2b108(); virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void add(Col_00e2b108* c); }; struct Col_00e2b108 { const void* s; u32 k; const void* m; const void* p; s8 off; s8 pd[3]; Hd_00e2b108 bp; void* own() const { return (char*)this + off; } };
struct Pair_00e2b108 { Hd_00e2b108* a; Hd_00e2b108* b; };
static inline Pt_00e2b108* gp(Hd_00e2b108* h) { Col_00e2b108* c = static_cast<Col_00e2b108*>(h->own()); if (h->type == 2) return static_cast<Pt_00e2b108*>(c->own()); return 0; }
void f_00e2b108(void* t, Pair_00e2b108& p) { if (p.a->type == 2) { gp(p.a)->add(static_cast<Col_00e2b108*>(p.b->own())); } if (p.b->type == 2) { gp(p.b)->add(static_cast<Col_00e2b108*>(p.a->own())); } }
// as ._Z10f_00e2b108PvR13Pair_00e2b108 00e2b108
