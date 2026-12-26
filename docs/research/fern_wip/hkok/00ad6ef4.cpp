extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
struct M { u64 z[5]; }; struct C { u64 z[3]; }; struct T { u8 z[200]; M m; M s; u8 z1[84]; ; volatile u32 st; };
extern double tk __asm__("lbl_015502a8");
extern "C" bool fn_00c5f334(T*);
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfcd8(M*);
extern "C" void fn_00adfd88(M*);
extern "C" { static __attribute__((noinline)) void fn_00ad5300(T* a0, int a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
extern "C" void fn_00ae00d0(void*, M*, s64);
extern "C" { static __attribute__((noinline)) bool fn_00acf1d4(T* a0) { bool r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline u64 ms(double n, double r) { return (u64)(r * n); }
void f(T* t) { if (unlikely(!fn_00c5f334(t))) return; fn_00adfe40(&t->m); __asm__ volatile("lwsync" : : : "memory"); t->st = 0; fn_00adfcd8(&t->s); fn_00adfd88(&t->m); fn_00ad5300(t, 0); fn_00adfe40(&t->m); double r = tk; while (!fn_00acf1d4(t)) { s64 n = tb(); fn_00ae00d0((char*)t + 264, &t->m, n + (s64)ms(1000.0, r)); } fn_00adfd88(&t->m); }
// as ._Z1fP1T 00ad6ef4
