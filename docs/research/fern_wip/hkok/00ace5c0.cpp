#include "wkc2.h"
#include <ppu_intrinsics.h>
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

struct Bf { char s[256]; }; struct Ov { int pr; u32 tp; void* a; void* b; u16 l1, l2; Bf p1; Bf p2; }; struct Ov_tw : Ov {};
struct AR { u8 z[2140]; u32 off; u32 z1; u32 n; Ov* g1(u32 i) { return n > i ? (Ov*)((u32)off + i * 532) : 0; } Ov* g2(u32 i) { u32 o = 0; if (n > i) o = i * 532; return (Ov*)((u32)off + o); } Ov& g3(u32 i) { if (i >= n) return ((Ov*)off)[0]; return ((Ov*)off)[i]; } };
struct T { u8 z[152]; u64 lk[3]; AR ar; }; struct T_tw : T {};
extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); void* fn_00bc80a0(void*, int, u32); u32 fn_00bc8710(const char*) __attribute__((nothrow, pure)); bool fn_00ac85a8(const char*, Bf*);
static __attribute__((noinline)) bool fn_00acaf50(u32 a) { bool r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; }
static __attribute__((noinline)) int fn_00acaedc(T* a, int b) { int r; __asm__("" : "=r"(r) : "r"(a), "r"(b)); stub_any(); return r; }
static __attribute__((noinline)) void fn_00accbb4(T* a, int b) { __asm__ volatile("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
static inline void sl(char* s, u16& n) { while (n != 0 && s[n - 1] == 47) { n--; s[n] = 0; } }
static inline void sl2(char* s, u16* n) { while (*n && s[*n - 1] == 47) s[--*n] = 0; }
static inline void sl3(char* s, u16& n) { while (n > 0 && s[n - 1] == 47) { --n; s[n] = 0; } }

int f(T* t, int pr, const char* p1, void* a, void* b, const char* p2, u32 tp) { if (unlikely(!fn_00acaf50(tp)) || unlikely(a && b)) return 0x80010707; int e = 0x80010706; fn_00adeb80(t->lk); int i = fn_00acaedc(t, pr); if (!unlikely(i < 0)) { AR& r = t->ar; Ov* v = t->ar.g2(i); fn_00bc80a0(v, 0, 532); v->pr = pr; fn_00ac85a8(p1, &v->p1); fn_00ac85a8(p2, &v->p2); v->l1 = fn_00bc8710(v->p1.s); v->l2 = fn_00bc8710(v->p2.s); v->a = a; v->b = b; v->tp = tp; while (v->l1 != 0 && v->p1.s[v->l1 - 1] == 47) { v->l1--; v->p1.s[v->l1] = 0; } while (v->l2 != 0 && v->p2.s[v->l2 - 1] == 47) { v->l2--; v->p2.s[v->l2] = 0; } fn_00accbb4(t, 0); e = 0; } fn_00adead4(t->lk); return e; }
// as ._Z1fP1TiPKcPvS3_S2_j 00ace5c0
