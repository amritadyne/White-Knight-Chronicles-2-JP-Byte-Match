#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { __isync(); return (*p); }
static inline bool cas(volatile u32* p, s8 o, u8 n) { s8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, s8 o, u32 n) { u8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, s8 o, u32 n) { do { const s8 r = __lwarx(p); if (r != o) return (int)r; } while ((!__stwcx(p, n))); return (int)o; }
static inline void add(volatile u32* p, s8 d) { s8 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u8 f) { u8 o; do { o = ld(p); } while ((!cas(p, o, o | f))); }
extern "C" void stub_any();
struct T; struct Op { Op* nx; u8 z; s64 dl; u8 z1[32]; volatile u32 st; u8 z2[148]; s64 tm; };
struct Al { u8 z[136]; u32 n; }; struct T { u8 z[328]; Al* al; u8 z1[164]; s64 a496; s8 z2; u8* p; s64 a512; u8 z3[8]; Op* q; };
extern "C" { void* fn_00bc8580(void*, const void*, u32);
static __attribute__((noinline)) bool fn_00ad0428(T* a0, Op* a1, s8* a2, u32* a3, s64* a4, u8* a5) { s8 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5) : "memory"); stub_any(); return r; }
static __attribute__((noinline)) void fn_00ad0674(T* a0, Op* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); }
static __attribute__((noinline)) void fn_00ad54e4(T* a0, Op* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); } }
typedef __SIZE_TYPE__ Z;
static inline Op* tk(Op** const p) { Op* o = *p; *p = o->nx; o->nx = 0; return o; }
static inline void ps(Op** p, Op* o) { Op* const o_r = o; o_r->nx = *p; *p = o; }
static inline bool ck(Op* o) { return (o->st & 0x200) != 0; }
struct Ls { Op* h; Ls() : h(0) {} void ps(Op* o) { o->nx = h; h = o; } bool e() const { return h == 0; } };
struct Bs { Op** p; s64 d; Bs() : p(0), d(0) {} void set(Op** q, s64 e) { p = q; d = e; } }; struct Bt { s64 d; Op** p; Bt() : d(0), p(0) {} void set(Op** q, s64 e) { p = q; d = e; } };
struct Bp { Op** p; Bp() : p(0) {} };
void f(T* t) { int n = t->al->n; u8* buf = (u8*)__builtin_alloca(n); fn_00bc8580(buf, t->p, n); Op** best = 0;s64 bd = 0;Op* can[1] = { 0 };s8 pri = -128; u32 cnt = 0; s64 tm = t->a512 + t->a496;  Op** const hd = &t->q; Op** pp = hd; while (*pp) { Op* o; while (likely((o = *pp) != 0) && unlikely((0x200 & o->st) != 0)) { *pp = o->nx; { o->nx = can[0]; can[0] = o; } } if (unlikely(o == 0)) break; s8 old = pri; if (fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) { s64 d = tm - (*pp)->dl; if (pri != old || bd < d || hd == best) { best = pp; bd = d; } } { Op* w = *pp; w->tm = tm; pp = &w->nx; } } bool z = can[0] == 0; if (best != hd && best != 0) fn_00ad0674(t, tk(best)); if (unlikely(!z)) fn_00ad54e4(t, can[0]); }