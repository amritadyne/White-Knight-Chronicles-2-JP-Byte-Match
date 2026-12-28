#include "wkc2.h"
#include "wkc2.h"
struct V8 { V8() {} int a, b; }; struct FF { u64 b0 : 1, z : 63; u32 g() { return b0; } };
extern "C" { static FF* __attribute__((noinline)) stub_0019fd14(void* p0) { FF* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { int fn_00041b4c(const V8*); void* fn_00041bd0(const V8*); }
struct T { char* p; int z; int n; char z1[24]; }; struct O5 { char z[44]; int n; T t[4]; };
extern "C" { static O5* __attribute__((noinline)) stub_0019fd0c(void* p0) { O5* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_0019ffe0(char* p0, char* p1, char* p2, void* p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" int fn_001a140c(const V8* a, int n, void* c) { O5* o = stub_0019fd0c(c); if (n > 1 && !stub_0019fd14(c)->g()) { int k = fn_00041b4c(&a[0]); if (k < o->n) { T* t = &o->t[k]; if (t->n > 1) { int m = fn_00041b4c(&a[1]); if (m < t->n - 1) { char* p = t->p + m * 2; stub_0019ffe0(p, p + 1, p + 2, c); stub_0019ffe0(p + 2, p + 1, p + 3, c); return 1; } } } } return 0; }
