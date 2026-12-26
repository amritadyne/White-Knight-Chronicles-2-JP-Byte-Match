extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" void fn_00adea8c(const char*, ...);
struct Tm_00ad9968 { double d; };
extern Tm_00ad9968 tm __asm__("lbl_TM");
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline s64 us() { return (u64)((double)tb() / tm.d); }
static inline float now() { return (float)((us() + 999) / 1000) / 1000000.0f; }
struct Op_00ad9968 { u32 z[13]; const char* nm; u32 z1; int pr; };
static inline void* c(const char* s) { if (s[0] != 0) return (void*)s; return 0; }
void f_00ad9968(Op_00ad9968* o, u64 a, u64 b) { fn_00adea8c("%09.4f: %14s op $%08X, off=$%016llX, len=$%08llX,             %s\n", now(), "psarc-cread", o ? o->pr : -1, a, b, o ? c(o->nm) : (void*)""); }
// as ._Z10f_00ad9968P11Op_00ad9968yy 00ad9968
