extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c70c70> struct Ar_00c70c70 { u32 cap; u32 n; T_00c70c70** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c70c70*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c70c70() { clr(); } };
struct Bf_00c70c70 { u32 n; char* p; ~Bf_00c70c70() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Be_00c70c70 { u32 n; char* p; ~Be_00c70c70() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0; } };
struct Op_00c70c70 { void* p; ~Op_00c70c70() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00c70c70 { void* p; int n; ~Of_00c70c70() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <int K> struct Pn_00c70c70 { void* p; u32 n; ~Pn_00c70c70() { if (p) { fn_00b2e380(p, n * K); p = 0; n = 0; } } };
template <int K> struct Av_00c70c70 { u32 cap; u32 n; void* d; ~Av_00c70c70() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } };
struct Pr_00c70c70 { void* p; u32 n; ~Pr_00c70c70() { if (p) fn_00b2e380(p, n); } };
struct stub_C_00c70c70 { virtual ~stub_C_00c70c70(); int z; };
struct L0_00c70c70 : stub_C_00c70c70 {  virtual ~L0_00c70c70() {} };
struct T_00c70c70 : L0_00c70c70 { Op_00c70c70 m0; Av_00c70c70<8> m1; virtual ~T_00c70c70(); };
T_00c70c70::~T_00c70c70() {}
// as ._ZN10T_00c70c70D1Ev 00c70c70
