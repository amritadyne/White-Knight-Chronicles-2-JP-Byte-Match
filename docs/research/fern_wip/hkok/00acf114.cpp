extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm { char* s; u32 h; }; struct SG { u32 z[3]; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");
extern "C" void fn_00ac7a50(char*, const char*, u32);
extern "C" { static __attribute__((noinline)) u32 fn_00aceee0(const char* a0) { u32 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
void f(Nm* n, const char* s) { char* d = n->s; if (likely(s != 0)) { fn_00ac7a50(d, s, sg.mx); n->h = fn_00aceee0(n->s); } else { *d = 0; n->h = 0; } }
// as ._Z1fP2NmPKc 00acf114
