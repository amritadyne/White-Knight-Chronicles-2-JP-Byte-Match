extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" void fn_00adea8c(const char*, ...);
struct Tm_00ad9350 { double d; };
extern Tm_00ad9350 tm __asm__("lbl_TM");
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline s64 us() { return (u64)((double)tb() / tm.d); }
static inline float now() { return (float)((us() + 999) / 1000) / 1000000.0f; }
struct Op_00ad9350 { u32 z[15]; int pr; u32 z2[36]; u32 st; };
void f_00ad9350(Op_00ad9350* o, const char* s, u64 a, u64 b, int c) { float t0 = now(); const char* n = (o->st >= 9 && o->st <= 11) ? "cache-pref-fil" : "cache-fill"; fn_00adea8c("%09.4f: %14s op $%08X, off=$%016llX, len=$%08llX, cacheID=%s, index=$%08X\n", t0, n, o->pr, a, b, s, c); }
// as ._Z10f_00ad9350P11Op_00ad9350PKcyyi 00ad9350
