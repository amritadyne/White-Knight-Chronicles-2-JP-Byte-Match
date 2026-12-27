extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c70b60 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c70b60() { clr(); } };
template <int K> struct Av_00c70b60 { u32 cap; u32 n; void* d; void clr() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } ~Av_00c70b60() { clr(); } };
struct stub_C_00c70b60 { virtual ~stub_C_00c70b60(); int z; };
struct L0_00c70b60 : stub_C_00c70b60 {  virtual ~L0_00c70b60() {} };
struct T_00c70b60 : L0_00c70b60 { Op_00c70b60 m0; Av_00c70b60<8> m1; virtual ~T_00c70b60(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 32); } };
T_00c70b60::~T_00c70b60() {}
// as ._ZN10T_00c70b60D0Ev 00c70b60
