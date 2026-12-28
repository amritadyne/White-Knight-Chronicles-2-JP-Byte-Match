extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
struct M_00ad6ef4 { u64 z[5]; }; struct C_00ad6ef4 { u64 z[3]; }; struct T_00ad6ef4 { u8 z[200]; M_00ad6ef4 m; M_00ad6ef4 s; u8 z1[84]; ; volatile u32 st; };
extern double tk __asm__("lbl_015502a8");
extern "C" bool fn_00c5f334(T_00ad6ef4*);
extern "C" void fn_00adfe40(M_00ad6ef4*);
extern "C" void fn_00adfcd8(M_00ad6ef4*);
extern "C" void fn_00adfd88(M_00ad6ef4*);
extern "C" { static __attribute__((noinline)) void stub_fn_00ad5300(T_00ad6ef4* a0, int a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
extern "C" void fn_00ae00d0(void*, M_00ad6ef4*, s64);
extern "C" { static __attribute__((noinline)) bool stub_fn_00acf1d4(T_00ad6ef4* a0) { bool r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline u64 ms(double n, double r) { return (u64)(r * n); }
void f_00ad6ef4(T_00ad6ef4* t) { if (unlikely(!fn_00c5f334(t))) return; fn_00adfe40(&t->m); __asm__ volatile("lwsync" : : : "memory"); t->st = 0; fn_00adfcd8(&t->s); fn_00adfd88(&t->m); stub_fn_00ad5300(t, 0); fn_00adfe40(&t->m); double r = tk; while (!stub_fn_00acf1d4(t)) { s64 n = tb(); fn_00ae00d0((char*)t + 264, &t->m, n + (s64)ms(500000000.0, r)); } fn_00adfd88(&t->m); }
// as ._Z10f_00ad6ef4P10T_00ad6ef4 00ad6ef4
