extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct Gm { int z; void* h; }; extern "C" { extern Gm* gm; void fn_00b794cc(void*, void*); }
struct L0 : stub_C {  virtual ~L0() {} };
struct L1 : L0 { Op m0; virtual ~L1() {} };
struct T : L1 { int z0[14]; void* f; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 72); } };
T::~T() { fn_00b794cc(gm->h, f); }
// as ._ZN1TD0Ev 00b55688
