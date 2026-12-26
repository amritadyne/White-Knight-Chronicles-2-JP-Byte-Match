extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00acf114 { char* s; u32 h; }; struct SG_00acf114 { u32 z[3]; u16 mx; }; extern SG_00acf114 sg __asm__("lbl_0141c5d8");
extern "C" void fn_00ac7a50(char*, const char*, u32);
extern "C" { static __attribute__((noinline)) u32 stub_fn_00aceee0(const char* a0) { u32 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
void f_00acf114(Nm_00acf114* n, const char* s) { char* d = n->s; if (likely(s != 0)) { fn_00ac7a50(d, s, sg.mx); n->h = stub_fn_00aceee0(n->s); } else { *d = 0; n->h = 0; } }
// as ._Z10f_00acf114P11Nm_00acf114PKc 00acf114
