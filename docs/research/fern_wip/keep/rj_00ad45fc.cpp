#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();

struct M { u64 z[5]; }; struct C { u64 z[3]; }; struct Fh { u32 z[21]; int n; }; struct Op { Op* nx; u32 z[6]; u32 fl; u32 z1[4]; u32 st; u32 z2[3]; int ty; u32 z3[23]; Fh* h; }; struct Op_tw : Op {};
struct W { u32 z[2]; Op* o; u32 z1[13]; }; struct T { u32 z[72]; M m; u32 z1[6]; u32 n; u32 z2[13]; C c; u32 z2a[1]; u32 io; u32 z2b[4]; volatile u32 run; u32 z3[17]; Op* hd; Op* hx; u32 z4[7]; W* w; };
extern "C" { void fn_00adfe40(M*); void fn_00adfd88(M*); void fn_00adfc28(C*); static __attribute__((noinline)) void fn_00ad4280(T* a, Op* b, W* c) { __asm__ volatile("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); }
static __attribute__((noinline)) bool fn_00ad0b98(T* a, Op* b) { bool r; __asm__("" : "=r"(r) : "r"(a), "r"(b)); stub_any(); return r; } void fn_00acf000(T*, Op*); }
struct T_tw : T {}; struct Lk { M* m; Lk(M* p) : m(p) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };
static inline Op* sk3(T* t, Op* o) { if (o->ty != 13) return o; do { Fh* h = o->h; Lk l(&t->m); if (h->n == 0) return o; o = o->nx; if (o == 0) return o; } while (o->ty == 13); return o; }
static inline Op* sk(T* t, Op* o) { while (o->ty == 13) { Fh* h = o->h; Lk l(&((T_tw*)t)->m); if (h->n == 0) return o; o = o->nx; if (o == 0) return 0; } return o; }
static inline bool rm(Op_tw** p, Op* o) { Op** q = (Op**)p; while (*q != o && *q != 0) q = &(*q)->nx; if (*q == o) { *q = o->nx; o->nx = 0; return true; } return false; }
static inline bool rm(Op** p, Op* o) { Op* c = *p; Op** q = p; while (c != o) { if (c == 0) return false; q = &c->nx; c = *q; } *q = o->nx; o->nx = 0; return true; }
static inline Op* pp(Op** p) { Op* o = *p; if (o != 0) { *p = o->nx; o->nx = 0; } return o; }

void f(T* t) { bool any = false; int busy = 0; u32 n = t->n; for (u32 i = 0; i < n; i++) { W* w = &((W*)t->w)[i]; u32 io = t->io; if (w->o != 0) { busy++; continue; } Op*& hr = t->hd; Op** hp = &hr; Op* o = hr; if (o == 0) break;
while (o->ty == 13) { Fh* h = o->h; fn_00adfe40(&t->m); bool z = h->n == 0; if (!z) { o = o->nx; z = o == 0; } fn_00adfd88(&t->m); if (z) break; } while (o != 0 && unlikely((o->st & 0x200) != 0)) o = o->nx;
if (i == io) { if (o == 0) continue; int k = 0; for (;;) { if (!(o->fl & 2)) { if (fn_00ad0b98(t, o) && !unlikely((o->st & 0x200) != 0)) break; } if (k++ == 15) { o = 0; break; } o = o->nx; if (unlikely(o == 0)) break; } }
if (o == 0) continue; rm(hp, o); fn_00ad4280(t, o, &((W*)t->w)[i]); busy++; any = true; }
if (unlikely(ld(&t->run) == 0) && busy == 0 && t->hx != 0) { Op* o = pp(&t->hx); fn_00ad4280(t, o, (W*)t->w); any = true; } if (any) fn_00adfc28(&t->c); }
// as ._Z1f 0