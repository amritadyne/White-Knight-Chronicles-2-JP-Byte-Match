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

struct Bf_00ace5c0 { char s[256]; }; struct Ov_00ace5c0 { int pr; u32 tp; void* a; void* b; u16 l1, l2; Bf_00ace5c0 p1; Bf_00ace5c0 p2; }; struct Ov_tw_00ace5c0 : Ov_00ace5c0 {};
struct AR_00ace5c0 { u8 z[2140]; u32 off; u32 z1; u32 n; Ov_00ace5c0* g1(u32 i) { return n > i ? (Ov_00ace5c0*)((u32)off + i * 532) : 0; } Ov_00ace5c0* g2(u32 i) { u32 o = 0; if (n > i) o = i * 532; return (Ov_00ace5c0*)((u32)off + o); } Ov_00ace5c0& g3(u32 i) { if (i >= n) return ((Ov_00ace5c0*)off)[0]; return ((Ov_00ace5c0*)off)[i]; } };
struct T_00ace5c0 { u8 z[152]; u64 lk[3]; AR_00ace5c0 ar; }; struct T_tw_00ace5c0 : T_00ace5c0 {};
extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); void* fn_00bc80a0(void*, int, u32); u32 fn_00bc8710(const char*) __attribute__((nothrow, pure)); bool fn_00ac85a8(const char*, Bf_00ace5c0*);
static __attribute__((noinline)) bool stub_fn_00acaf50(u32 a) { bool r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; }
static __attribute__((noinline)) int stub_fn_00acaedc(T_00ace5c0* a, int b) { int r; __asm__("" : "=r"(r) : "r"(a), "r"(b)); stub_any(); return r; }
static __attribute__((noinline)) void stub_fn_00accbb4(T_00ace5c0* a, int b) { __asm__ volatile("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
static inline void sl(char* s, u16& n) { while (n != 0 && s[n - 1] == 47) { n--; s[n] = 0; } }
static inline void sl2(char* s, u16* n) { while (*n && s[*n - 1] == 47) s[--*n] = 0; }
static inline void sl3(char* s, u16& n) { while (n > 0 && s[n - 1] == 47) { --n; s[n] = 0; } }

int f_00ace5c0(T_00ace5c0* t, int pr, const char* p1, void* a, void* b, const char* p2, u32 tp) { if (unlikely(!stub_fn_00acaf50(tp)) || unlikely(a && b)) return 0x80010707; int e = 0x80010706; fn_00adeb80(t->lk); int i = stub_fn_00acaedc(t, pr); if (!unlikely(i < 0)) { AR_00ace5c0& r = t->ar; Ov_00ace5c0* v = t->ar.g2(i); fn_00bc80a0(v, 0, 532); v->pr = pr; fn_00ac85a8(p1, &v->p1); fn_00ac85a8(p2, &v->p2); v->l1 = fn_00bc8710(v->p1.s); v->l2 = fn_00bc8710(v->p2.s); v->a = a; v->b = b; v->tp = tp; while (v->l1 != 0 && v->p1.s[v->l1 - 1] == 47) { v->l1--; v->p1.s[v->l1] = 0; } while (v->l2 != 0 && v->p2.s[v->l2 - 1] == 47) { v->l2--; v->p2.s[v->l2] = 0; } stub_fn_00accbb4(t, 0); e = 0; } fn_00adead4(t->lk); return e; }
// as ._Z10f_00ace5c0P10T_00ace5c0iPKcPvS3_S2_j 00ace5c0
