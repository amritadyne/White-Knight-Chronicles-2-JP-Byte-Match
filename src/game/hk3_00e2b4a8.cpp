// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Col_00e2b4a8; struct Hd_00e2b4a8 { u32 id; s8 type; s8 off; void* own() const { return (char*)this + off; } };
struct Pt_00e2b4a8 { virtual ~Pt_00e2b4a8(); virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void add(Col_00e2b4a8* c); }; struct Col_00e2b4a8 { const void* s; u32 k; const void* m; const void* p; s8 off; s8 pd[3]; Hd_00e2b4a8 bp; void* own() const { return (char*)this + off; } };
struct Pair_00e2b4a8 { Hd_00e2b4a8* a; Hd_00e2b4a8* b; };
static inline Pt_00e2b4a8* gp(Hd_00e2b4a8* h) { Col_00e2b4a8* c = static_cast<Col_00e2b4a8*>(h->own()); if (h->type == 2) return static_cast<Pt_00e2b4a8*>(c->own()); return 0; }
void f_00e2b4a8(void* t, Pair_00e2b4a8& p) { if (p.a->type == 2) { gp(p.a)->add(static_cast<Col_00e2b4a8*>(p.b->own())); } if (p.b->type == 2) { gp(p.b)->add(static_cast<Col_00e2b4a8*>(p.a->own())); } }
// as ._Z10f_00e2b4a8PvR13Pair_00e2b4a8 00e2b4a8
