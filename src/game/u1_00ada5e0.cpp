extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { int fn_010589a8(const char*, void*); void fn_00ad88bc(void*, const char*, const char*); }
struct SG_00ada5e0 { u32 z[6]; u32 fl; }; extern SG_00ada5e0 sg __asm__("lbl_SG");
struct T_00ada5e0 { u8 z[746]; char p[4]; };
int f_00ada5e0(T_00ada5e0* t) { if (unlikely(sg.fl & 16)) fn_00ad88bc(0, "cellFsStat", t->p); u64 st[8]; return fn_010589a8(t->p, st) == 0; }
// as ._Z10f_00ada5e0P10T_00ada5e0 00ada5e0
