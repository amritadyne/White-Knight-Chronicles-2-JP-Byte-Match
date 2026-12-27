extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00086c5c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00086c80(void* p0) { stub_any(); }
extern "C" u8 __attribute__((noinline)) stub_00087edc(void* p0, void* p1, void* p2) { stub_any(); return 0; }
struct V_000883e4 { char p[16]; V_000883e4() { stub_00086c5c(this); } ~V_000883e4() { stub_00086c80(this); } };
extern "C" void __attribute__((noinline)) stub_00086b30(void* p0, float p1) { stub_any(); }
extern "C" u8 fn_000883e4(void* t, void* b, float c) { V_000883e4 v; stub_00086b30(&v, c); return stub_00087edc(t, b, &v); }
// as .fn_000883e4 000883e4
