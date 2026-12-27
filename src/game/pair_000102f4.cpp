#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
static inline bool nob(bool b) { if (b) return false; return true; }
static inline bool nob2(bool b) { return b ? false : true; }
static inline int noi(bool b) { if (b) return 0; return 1; }
extern "C" { static void __attribute__((noinline)) stub_00010280() { __asm__ volatile ("" : : ); } } extern "C" { static void __attribute__((noinline)) stub_000102a8() { __asm__ volatile ("" : : ); } } extern "C" { void fn_00bc2e00(); void fn_00bc2e10(); } struct S { int a; void go() { stub_00010280(); fn_00bc2e00(); fn_00bc2e10(); stub_000102a8(); } }; struct H; static inline void in(H* p) { fn_00bc2e00(); fn_00bc2e10(); } extern "C" void fn_000102f4(S* s) { s->go(); }
