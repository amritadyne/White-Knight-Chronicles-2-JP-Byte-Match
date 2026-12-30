#include "wkc2.h"
struct Mm_00cd8284 { virtual void* al(int a, int n, int cl); };
extern __thread Mm_00cd8284* tls_00bdd1b0_0;
struct Q_00cd8284 { char* p; char z[12]; Q_00cd8284() {} Q_00cd8284(char* q) : p(q) {} void operator=(char* q) { p = q; } char*& r() { return p; } char* v() const { return p; } } __attribute__((aligned(16)));
struct S_00cd8284 { Q_00cd8284 m_0, m_16, m_32; char m_48; S_00cd8284(int n); };
S_00cd8284::S_00cd8284(int n) { m_16 = (char*)tls_00bdd1b0_0->al(128, n, 20); m_32 = m_16.v() + n; m_0 = m_16; m_48 = 0; }
// as ._ZN10S_00cd8284C2Ei 00cd8284
// as ._ZN10S_00cd8284C1Ei 00cd8324
