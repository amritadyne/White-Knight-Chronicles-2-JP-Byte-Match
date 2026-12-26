extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" void fn_00adea8c(const char*, ...);
struct Tm_00ad89d4 { double d; };
extern Tm_00ad89d4 tm __asm__("lbl_TM");
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline s64 us() { return (u64)((double)tb() / tm.d); }
static inline float now() { return (float)((us() + 999) / 1000) / 1000000.0f; }
struct Op_00ad89d4 { u32 z[13]; const char* nm; u32 z1; int pr; };
static inline int pr(Op_00ad89d4* o) { return o ? o->pr : -1; }
static inline const char* nm(Op_00ad89d4* o) { return o ? (*o->nm ? o->nm : 0) : ""; }
void f_00ad89d4(Op_00ad89d4* o, const char* s, const char* t, const char* u) { fn_00adea8c("%09.4f: %14s op $%08X, %-49s %-30s\n", now(), s, pr(o), t, u); }
// as ._Z10f_00ad89d4P11Op_00ad89d4PKcS2_S2_ 00ad89d4
