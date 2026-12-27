extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00086c5c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00086c80(void* p0) { stub_any(); }
extern "C" u8 __attribute__((noinline)) stub_00087edc(void* p0, void* p1, void* p2) { stub_any(); return 0; }
struct V_00088488 { char p[16]; V_00088488() { stub_00086c5c(this); } ~V_00088488() { stub_00086c80(this); } };
extern "C" void __attribute__((noinline)) stub_00086b74(void* p0, int p1) { stub_any(); }
extern "C" u8 fn_00088488(void* t, void* b, int c) { V_00088488 v; stub_00086b74(&v, c); return stub_00087edc(t, b, &v); }
// as .fn_00088488 00088488
