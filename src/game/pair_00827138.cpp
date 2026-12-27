#include "wkc2.h"
#include "wkc2.h"
struct X5 { char z[8]; u8 k; };
extern "C" { static int __attribute__((noinline)) stub_00826c68(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00826dd0(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00827018(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00826ffc(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00826b34(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_008270b8(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00826ed8(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00826bd0(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00827068(X5* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_00827138(X5* x) { if (!x) return 0; switch (x->k) { case 16: return 13; case 17: return 74; case 32: return stub_00826b34(x); case 48: return stub_00826bd0(x); case 81: return stub_00826c68(x); case 82: return stub_00826dd0(x); case 83: return stub_00826ed8(x); case 96: return stub_00827018(x); case 112: return stub_00826ffc(x); case 129: return stub_00827068(x); case 130: return stub_008270b8(x); } return 0; }
