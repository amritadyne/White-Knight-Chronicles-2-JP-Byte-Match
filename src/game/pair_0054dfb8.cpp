#include "wkc2.h"
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
#define fn_00bc2f30(a, b, c) memset((void*)(a), (int)(b), (__SIZE_TYPE__)(c))
struct Q { u32 z; int k; char p[104]; }; struct O { char p[792]; void* m; }; extern "C" { void fn_00568224(void*); void fn_00562aa8(void*, int, int); O* fn_00562e6c(void*, int); int fn_00578ec8(void*, Q**);   } extern "C" static bool __attribute__((noinline)) stub_0054bb74() { bool r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static void* __attribute__((noinline)) stub_0054bb50() { void* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
 struct Ls { Q* a[256]; Ls() { for (int i = 0; i < 256; i++) a[i] = 0; } };
extern "C" {
extern "C" void fn_0054dfb8() { if (stub_0054bb74()) return; void* t = stub_0054bb50(); fn_00568224(t); fn_00562aa8(t, 1, 1); void* m = fn_00562e6c(t, 1)->m; Ls l; int n = fn_00578ec8(m, l.a); for (int i = 0; n != i; i++) { Q* q = l.a[i]; if (q->k == 23) fn_00bc2f30(q, 0, 112); } }
}
