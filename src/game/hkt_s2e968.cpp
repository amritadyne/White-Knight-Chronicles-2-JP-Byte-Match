#include "wkc2.h"
typedef __vector float V4;
struct Q1 { void* p; int pad[3]; } __attribute__((aligned(16)));
struct Q2 { union { void* p; int pad[4]; V4 v; }; };
struct Q3 { union { V4 v; struct { void* p; int pad[3]; } s; }; };
struct Q4 { void* p; u64 a; } __attribute__((aligned(16)));
struct Q5 { void* p; void* q; void* r; void* s; } __attribute__((aligned(16)));
struct S_00c2e968 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();  virtual void f(void* a, void* v); };
extern "C" void fn_00c2e968(S_00c2e968* self, void* a, void* b) { Q1 u = {b}; self->f(a, &u); }
struct S_00c2e9bc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();  virtual void f(void* a, void* v); };
extern "C" void fn_00c2e9bc(S_00c2e9bc* self, void* a, void* b) { Q1 u = {b}; self->f(a, &u); }
