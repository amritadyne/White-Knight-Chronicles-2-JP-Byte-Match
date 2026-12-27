#include "wkc2.h"
struct Nd_00abedc8 { Nd_00abedc8* m_0; char z[136]; char m_140[256]; int m_396; char m_400[88]; }; struct Da_00abedc8 { char z[316]; Nd_00abedc8* m_316; }; extern "C" { u32 fn_00bc8710(const char*) __attribute__((pure)); int fn_00bcdd80(const char*, const char*, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Sg_00abedc8 { u64 a[11]; };
int f_00abedc8(Da_00abedc8* p, const char* s, void* o) { int n = fn_00bc8710(s); for (Nd_00abedc8* e = p->m_316; e; e = e->m_0) { if (e->m_396 != n) continue; if (fn_00bcdd80(e->m_140, s, n)) continue; if (o) fn_00bc8580(o, e->m_400, 88); return 1; } return 0; }
// as ._Z10f_00abedc8P11Da_00abedc8PKcPv 00abedc8
