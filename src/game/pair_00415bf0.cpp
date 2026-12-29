#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

static inline char* bpc_(const void* p) { return (char*)p; } static inline __SIZE_TYPE__ bpu_(const void* p) { return (__SIZE_TYPE__)p; } static inline char* bpn_(const void* p) { char* q = (char*)p; return q; }
struct E { ZE0_ k; u32 z[3]; }; struct T1 { u32 z[4]; E e[1]; }; extern "C" static T1* __attribute__((noinline)) stub_00415bb4() { T1* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static int __attribute__((noinline)) stub_00415b78() { int r; __asm__ volatile ("" : "=r"(r) : ); return r; }

extern "C" {
E* fn_00415bf0(u32 k) {  int lo = 0; T1* t = stub_00415bb4(); int hi = stub_00415b78() - 1; E* r_; while (lo <= hi) { int m = (hi - lo + 1) / 2 + lo; E* e = &((__typeof__(&t->e[0]))bpc_(t->e))[m]; if (k == e->k) { r_ = (E*)(e); goto out_; } if (k < e->k) hi = m - 1; else lo = 1 + m; } r_ = (E*)(0); out_: return r_;  }
}
