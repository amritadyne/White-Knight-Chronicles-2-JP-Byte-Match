extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c65c78 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c65c78() { clr(); } };
struct stub_C_00c65c78 { virtual ~stub_C_00c65c78(); int z; };
struct L0_00c65c78 : stub_C_00c65c78 { Bf_00c65c78 m0; virtual ~L0_00c65c78() {} };
struct L1_00c65c78 : L0_00c65c78 {  virtual ~L1_00c65c78() {} };
struct T_00c65c78 : L1_00c65c78 { Bf_00c65c78 m0; virtual ~T_00c65c78(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 224); } };
T_00c65c78::~T_00c65c78() {}
// as ._ZN10T_00c65c78D0Ev 00c65c78
