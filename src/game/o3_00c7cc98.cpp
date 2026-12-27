extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c7cc98 { char c[K]; };
struct Op_00c7cc98 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7cc98() { clr(); } };
template <int K> struct Pn_00c7cc98 { Kt_00c7cc98<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7cc98() { clr(); } };
struct stub_C_00c7cc98 { virtual ~stub_C_00c7cc98(); int z; };
struct L0_00c7cc98 : stub_C_00c7cc98 {  virtual ~L0_00c7cc98() {} };
struct L1_00c7cc98 : L0_00c7cc98 { int z0[1]; Op_00c7cc98 m0; virtual ~L1_00c7cc98() {} };
struct T_00c7cc98 : L1_00c7cc98 { Pn_00c7cc98<8> m0; virtual ~T_00c7cc98(); };
T_00c7cc98::~T_00c7cc98() {}
// as ._ZN10T_00c7cc98D1Ev 00c7cc98
