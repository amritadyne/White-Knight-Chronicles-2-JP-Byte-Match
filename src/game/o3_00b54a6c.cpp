extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00b54a6c> struct Ar_00b54a6c { u32 cap; u32 n; T_00b54a6c** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00b54a6c*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00b54a6c() { clr(); } };
struct Bf_00b54a6c { u32 n; char* p; ~Bf_00b54a6c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Be_00b54a6c { u32 n; char* p; ~Be_00b54a6c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0; } };
struct Op_00b54a6c { void* p; ~Op_00b54a6c() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b54a6c { void* p; int n; ~Of_00b54a6c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <int K> struct Pn_00b54a6c { void* p; u32 n; ~Pn_00b54a6c() { if (p) { fn_00b2e380(p, n * K); p = 0; n = 0; } } };
template <int K> struct Av_00b54a6c { u32 cap; u32 n; void* d; ~Av_00b54a6c() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } };
struct Pr_00b54a6c { void* p; u32 n; ~Pr_00b54a6c() { if (p) fn_00b2e380(p, n); } };
struct stub_C_00b54a6c { virtual ~stub_C_00b54a6c(); int z; };
struct L0_00b54a6c : stub_C_00b54a6c {  virtual ~L0_00b54a6c() {} };
struct L1_00b54a6c : L0_00b54a6c { Op_00b54a6c m0; virtual ~L1_00b54a6c() {} };
struct T_00b54a6c : L1_00b54a6c {  virtual ~T_00b54a6c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 12); } };
T_00b54a6c::~T_00b54a6c() {}
// as ._ZN10T_00b54a6cD0Ev 00b54a6c
