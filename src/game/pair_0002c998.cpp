#include "wkc2.h"
extern "C" static u32 __attribute__((noinline)) stub_0002b45c(int p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
struct O { char p[36]; u32 h; char q[16]; u32 k; }; struct P16 { int id; u32 a; int b, c; }; extern "C" { int fn_0002f4ac(void*, u32, int); void fn_00030b10(void*, int, int, int, int); } inline bool in(const int* t, int id) { for (; *t != -1; t++) if (*t == id) return true; return false; }
extern "C" {
extern "C" bool fn_0002c998(P16 p) { int t[] = {17, 18, 19, -1}; if (!in(t, p.id)) return (0); u32 o = stub_0002b45c(p.id); if ((void*)(o) == 0|| !((O*)o)->h) return (0); u32 w = stub_0002b45c(28); if (!w) return (0); fn_0002f4ac((void*)w, ((O*)o)->k, 0); fn_00030b10((void*)o, 0, 0, 1, 0); return (1); }
}
