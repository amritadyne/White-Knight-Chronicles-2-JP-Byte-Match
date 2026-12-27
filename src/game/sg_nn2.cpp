#include "wkc2.h"
extern "C" {
int fn_00a95398(int, int, int);
void fn_00aa5d44(u32, const char*, int, const char*, int, int);
static int __attribute__((noinline)) stub_00aa150c(int p0, int p1, int p2, int p3, int p4, int p5) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }
extern u32 g_0141b690_[1], g_0143156c_[1];
int fn_00aa2204(int a, int b, int c) {
    if (fn_00a95398(a, b, 0) != 0) return stub_00aa150c(0, a, b, 0, c, 0);
    if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1109, "unknown wave (%d,%d)\n", a, b);
    return -2;
}
int fn_00bc97a0(const char*, const char*);
struct E20 { const char* n; u32 z[4]; };
int fn_00a7bb04(E20* e, int n, const char* s) {
    for (int i = 0; i < n; i++) if (fn_00bc97a0(e[i].n, s) == 0) return i;
    return -1;
}
struct Tb { u32 z[13]; const char** d; int n; };
void fn_00ab515c(char* d, const char* s, int n) { while (*s && n > 1) { *d++ = *s++; n--; } *d = 0; }
void fn_00aa483c(char* d, const char* s, int n) { while (*s && n > 1) { *d++ = *s++; n--; } *d = 0; }
}
