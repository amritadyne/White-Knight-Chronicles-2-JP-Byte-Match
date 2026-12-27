extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c65884 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c65884() { clr(); } };
template <int K> struct Av_00c65884 { u32 cap; u32 n; void* d; void clr() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } ~Av_00c65884() { clr(); } };
struct stub_C_00c65884 { virtual ~stub_C_00c65884(); int z; };
struct L0_00c65884 : stub_C_00c65884 { Bf_00c65884 m0; virtual ~L0_00c65884() {} };
struct L1_00c65884 : L0_00c65884 {  virtual ~L1_00c65884() {} };
struct T_00c65884 : L1_00c65884 { int z0[16]; Av_00c65884<16> m0; Av_00c65884<16> m1; virtual ~T_00c65884(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 104); } };
T_00c65884::~T_00c65884() {}
// as ._ZN10T_00c65884D0Ev 00c65884
