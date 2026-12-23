extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
extern "C" { extern void* gv; void fn_00b79238(void*, void*); void fn_00b7a1d4(void*, void*); }
struct L0 : stub_C { Bf m0; virtual ~L0() {} };
struct L1 : L0 {  virtual ~L1() {} };
struct L2 : L1 {  virtual ~L2() {} };
struct T : L2 { void* f; void* g; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 24); } };
T::~T() { if (f) fn_00b79238(gv, f); if (g) fn_00b7a1d4(gv, g); }
// as ._ZN1TD0Ev 00c7dafc
