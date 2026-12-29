#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct R4 { float x, y, z, w; }; struct Q { char p[72]; u8 k72; }; struct Z { char p[556]; float k556; }; extern "C" { void fn_005a9d30(void*, R4*, Q*, int); void fn_005a9dcc(void*, R4*, Q*, int); Z* fn_005a28fc(); u32 fn_005c0588(void*); u32 fn_005c05c8(void*); float fn_005c0578(void*); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) int stub_005613b4(int a0, float a1) { int r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "f"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_0055f154(void* a0, u32 a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }

static inline float ps(float v) { return v >= 0.0f ? v : 0.0f; }
extern "C" void fn_0056146c(void* a, void* b, R4* r, Q* q, void* k) { if (q->k72) fn_005a9d30(a, r, q, 0); else fn_005a9dcc(a, r, q, 0); r->x = ps(r->x); r->y = ps(r->y); r->z = ps(r->z); r->w = ps(r->w); float f = fn_005a28fc()->k556; r->x = stub_005613b4((int)r->x, f); r->y = stub_005613b4((int)r->y, f); r->z = stub_005613b4((int)r->z, f); r->w = stub_005613b4((int)r->w, f); if (k) { if (stub_0055f154(b, fn_005c0588(k))) { r->x = fn_005c0578(k); r->z = fn_005c0578(k); } if (stub_0055f154(b, fn_005c05c8(k))) { r->y = fn_005c0578(k); r->w = fn_005c0578(k); } } }