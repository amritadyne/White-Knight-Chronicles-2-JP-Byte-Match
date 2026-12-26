struct D;
extern "C" { static __attribute__((noinline)) void fn_00ae6c50(D* a0) { __asm__ volatile("" : : "r"(a0) : "memory"); stub_any(); } }
struct Vt { void* p[4]; };
extern "C" char lbl_01366330[], lbl_01366258[];
struct VP { void* p; VP() {} VP(void* x) : p(x) {} };
struct T { void* volatile vt; volatile int f; void ini() { f = -1; } void sv(void* v) { vt = v; } }; struct R { T t; R() {} ~R() { t.vt = lbl_01366330; } };
struct Q { R r; Q(); };
Q::Q() { r.t.f = -1; r.t.vt = lbl_01366258; fn_00ae6c50((D*)&r); }
// as ._ZN1QC1Ev 0