extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct E { int z; Hk<u16> a; };
struct V4 { int z[4]; };
struct stub_B { virtual ~stub_B(); int z[39]; };
struct T : stub_B { Hk<V4> a; Hk<int> b[3]; int n; int m; E* d; virtual ~T(); };
T::~T() { for (int i = 0; i < n; i++) d[i].~E(); fn_00c90708(tls_00bdd1b0_0.f_0, d); }
// as ._ZN1TD1Ev 00e899b0
