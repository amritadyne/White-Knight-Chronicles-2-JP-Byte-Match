#include "wkc2.h"


extern "C" {

void* fn_00031c3c(void*, int, int, int);
int fn_00038f84(void*);
int fn_00038fc0(void*, void*, int);
int fn_0003928c(void*, void*);
int fn_000394a4(void*, void*);
int fn_00039a08(void*);
int fn_0037a360(void*);
void* fn_0037a39c(void*, int);
void* fn_0037a3c4(void*, int);
static int __attribute__((noinline)) stub_0045091c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct L { u32 a[16]; }; struct S { L* l; void* h; }; extern S* g_00450e1c_0; extern char g_00450e1c_1[];
extern "C" int fn_00450e1c(S* s, void* a, void* b, int n) { if (a == 0 || b == 0 || n == 0) return 0; if (!(u8)fn_0037a360(a)) return 0; stub_0045091c(s); s->h = a; void* q = fn_0037a39c(a, 0); if (!q) return 0; L* l0 = (L*)fn_00031c3c(q, 64, 16, 0); s->l = l0; if (l0) __builtin_memset(l0, 0, 64); g_00450e1c_0 = s; char l[2096] __attribute__((aligned(8))); fn_00038f84(l); fn_000394a4(l, g_00450e1c_1); fn_00038fc0(l, b, n); fn_0003928c(l, fn_0037a3c4(a, 1)); fn_00039a08(l); g_00450e1c_0 = 0; return 1; }
}
