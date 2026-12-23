extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T> struct Ar { u32 cap; u32 n; T** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar() { clr(); } };
struct Bf { u32 n; char* p; ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Be { u32 n; char* p; ~Be() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0; } };
struct Op { void* p; ~Op() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of { void* p; int n; ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <int K> struct Pn { void* p; u32 n; ~Pn() { if (p) { fn_00b2e380(p, n * K); p = 0; n = 0; } } };
template <int K> struct Av { u32 cap; u32 n; void* d; ~Av() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } };
struct Pr { void* p; u32 n; ~Pr() { if (p) fn_00b2e380(p, n); } };
struct stub_C { virtual ~stub_C(); int z; };
struct L0 : stub_C {  virtual ~L0() {} };
struct L1 : L0 {  virtual ~L1() {} };
struct L2 : L1 {  virtual ~L2() {} };
struct T : L2 {  virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 20); } };
T::~T() {}
// as ._ZN1TD0Ev 00c7ca48
