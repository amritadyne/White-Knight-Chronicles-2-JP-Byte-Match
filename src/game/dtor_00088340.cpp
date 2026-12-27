extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00086c5c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00086c80(void* p0) { stub_any(); }
extern "C" u8 __attribute__((noinline)) stub_00087edc(void* p0, void* p1, void* p2) { stub_any(); return 0; }
struct V_00088340 { char p[16]; V_00088340() { stub_00086c5c(this); } ~V_00088340() { stub_00086c80(this); } };
extern "C" void __attribute__((noinline)) stub_00086aec(void* p0, void* p1) { stub_any(); }
extern "C" u8 fn_00088340(void* t, void* b, void* c) { V_00088340 v; stub_00086aec(&v, c); return stub_00087edc(t, b, &v); }
// as .fn_00088340 00088340
