#include "wkc2.h"
#include "wkc2.h"
struct A8 { int a, b, c; }; struct N { char z[52]; int h; N* par; N* ch; N* pv; N* nx; }; extern "C" { static N* __attribute__((noinline)) stub_0004c184(void* p0) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static N* __attribute__((noinline)) stub_0004bc20(N* p0, void* p1) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00052f80(void* p0, N* p1, N* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { static void __attribute__((noinline)) stub_00052954(N* p0, N* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { A8 fn_0002b48c(int); void fn_00bd4c54(N*, A8, N*); }
extern "C" void fn_00053060(void* s, void* a, void* k) { N* r = stub_0004c184(s); if (!r) return; N* n = stub_0004bc20(r, k); if (!n) return; stub_00052f80(s, r, n->ch); stub_00052954(r, n); if (n->pv) n->pv->nx = n->nx; else if (n->par) n->par->ch = n->nx; if (n->nx) n->nx->pv = n->pv; fn_00bd4c54(n, fn_0002b48c(n->h), n); }
