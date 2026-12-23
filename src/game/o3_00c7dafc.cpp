extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7dafc { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7dafc() { clr(); } };
struct stub_C_00c7dafc { virtual ~stub_C_00c7dafc(); int z; };
extern "C" { extern void* gv; void fn_00b79238(void*, void*); void fn_00b7a1d4(void*, void*); }
struct L0_00c7dafc : stub_C_00c7dafc { Bf_00c7dafc m0; virtual ~L0_00c7dafc() {} };
struct L1_00c7dafc : L0_00c7dafc {  virtual ~L1_00c7dafc() {} };
struct L2_00c7dafc : L1_00c7dafc {  virtual ~L2_00c7dafc() {} };
struct T_00c7dafc : L2_00c7dafc { void* f; void* g; virtual ~T_00c7dafc(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 24); } };
T_00c7dafc::~T_00c7dafc() { if (f) fn_00b79238(gv, f); if (g) fn_00b7a1d4(gv, g); }
// as ._ZN10T_00c7dafcD0Ev 00c7dafc
