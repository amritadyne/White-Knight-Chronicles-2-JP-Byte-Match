extern "C" void stub_any();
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
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
struct T; struct Vd { virtual void v0(); virtual void v1(T*, u32, int, int); };
struct M { u64 z[5]; }; struct C { u64 z[3]; }; struct T { virtual void v0(); u8 z[196]; M m; M s; u8 z1[48]; void* md; u8 z3[32]; ; volatile u32 st; };
extern double tk __asm__("lbl_015502a8");
extern "C" bool fn_00c5f334(T*);
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfcd8(M*);
extern "C" void fn_00adfd88(M*);
extern "C" void fn_00ae00d0(void*, M*, s64);
extern "C" { static __attribute__((noinline)) bool fn_00acf1d4(T* a0) { bool r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline u64 ms(double n, double r) { return (u64)(r * n); }
extern volatile u32 gl __asm__("lbl_0153d244");
extern "C" void fn_00ac9870(void*);
extern "C" { static __attribute__((noinline)) Vd* fn_00acf1b0(T* a0) { Vd* r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline bool cr(u32 o, u32 n, volatile u32* p) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline bool cr2(u32 o, volatile u32* p) { return cas(p, o, 0); }
extern T* volatile glp __asm__("lbl_0153d244");
static inline T* casp(T* volatile* p, T* o, T* n) { return (T*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline void cr3(T* t) { u32 o = (u32)t; u32 r; do { r = __lwarx(&gl); if (r != o) break; } while (!__stwcx(&gl, 0)); }
static inline void cas2(u32 o) { u32 n = 0; volatile u32* p = &gl; u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); }
void f(T* t) { if (unlikely(!fn_00c5f334(t))) return; T* me = t; casp(&glp, me, (T*)0); fn_00adfe40(&t->m); __asm__ volatile("lwsync" : : : "memory"); t->st = 0; fn_00adfcd8(&t->s); double r = tk; while (!fn_00acf1d4(t)) { s64 n = tb(); fn_00ae00d0((char*)t + 264, &t->m, n + (s64)ms(1000.0, r)); } fn_00adfd88(&t->m);  fn_00ac9870(t->md); Vd* v = fn_00acf1b0(t); t->v0(); v->v1(t, 0x10100103, 0, 0); }
// as ._Z1fP1T 00ad6d08
