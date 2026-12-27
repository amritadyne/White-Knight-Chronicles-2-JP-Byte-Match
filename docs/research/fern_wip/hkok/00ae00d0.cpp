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

struct Cv { u32 w[2]; }; struct Cd { u32 z[2]; const char* nm; u32 z1; Cv cv; };
struct Tm { double s; double d; }; extern Tm tm __asm__("lbl_015502a0");
struct Cd_tw : Cd {}; extern "C" { int fn_0105afa8(Cv*, s64); static __attribute__((noinline)) void fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } const char* fn_00bcdd90(int); }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline s64 us(s64 t) { return (u64)((double)t / tm.d); }
static inline u64 ms(s64 t) { return (us(t) + 999) / 1000; }
int f(Cd* c, void* m, s64 e) { Cv* p = &c->cv; Cd_tw* d = (Cd_tw*)c; if (unlikely(p->w[0] == 0)) { fn_00adea8c("wait for invalid cond '%s'\n", c->nm); return 0; } u64 to = 0; if (e != 0) { s64 n = tb(); if (e < n) to = 1; else { to = ms(e - n); if (to == 0) to = 1; } } int r = fn_0105afa8(p, to); if (unlikely(r != 0)) { if (unlikely(r != (int)0x8001000b)) fn_00adea8c("sys_lwcond_wait failed for cond '%s': %d (%s)\n", c->nm, r, fn_00bcdd90(r)); return 0; } return 1; }
// as ._Z1fP2CdPvx 00ae00d0
