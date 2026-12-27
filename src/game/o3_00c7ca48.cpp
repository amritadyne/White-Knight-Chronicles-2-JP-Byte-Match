extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c7ca48> struct Ar_00c7ca48 { u32 cap; u32 n; T_00c7ca48** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c7ca48*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c7ca48() { clr(); } };
struct Bf_00c7ca48 { u32 n; char* p; ~Bf_00c7ca48() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Be_00c7ca48 { u32 n; char* p; ~Be_00c7ca48() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0; } };
struct Op_00c7ca48 { void* p; ~Op_00c7ca48() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00c7ca48 { void* p; int n; ~Of_00c7ca48() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <int K> struct Pn_00c7ca48 { void* p; u32 n; ~Pn_00c7ca48() { if (p) { fn_00b2e380(p, n * K); p = 0; n = 0; } } };
template <int K> struct Av_00c7ca48 { u32 cap; u32 n; void* d; ~Av_00c7ca48() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } };
struct Pr_00c7ca48 { void* p; u32 n; ~Pr_00c7ca48() { if (p) fn_00b2e380(p, n); } };
struct stub_C_00c7ca48 { virtual ~stub_C_00c7ca48(); int z; };
struct L0_00c7ca48 : stub_C_00c7ca48 {  virtual ~L0_00c7ca48() {} };
struct L1_00c7ca48 : L0_00c7ca48 {  virtual ~L1_00c7ca48() {} };
struct L2_00c7ca48 : L1_00c7ca48 {  virtual ~L2_00c7ca48() {} };
struct T_00c7ca48 : L2_00c7ca48 {  virtual ~T_00c7ca48(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 20); } };
T_00c7ca48::~T_00c7ca48() {}
// as ._ZN10T_00c7ca48D0Ev 00c7ca48
