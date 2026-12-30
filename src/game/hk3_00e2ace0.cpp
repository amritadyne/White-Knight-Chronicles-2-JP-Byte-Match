#include "wkc2.h"
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" void fn_00c86620(void* a, int n);
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } int gs() const { return n; } T& operator[](int i) { return d[i]; }
 void pb(const T& t) { if (n == cp()) fn_00c86620(this, sizeof(T)); d[n++] = t; }
 void cd() { if (c >= 0) TM->de(d, cp() * sizeof(T), 24); d = 0; n = 0; c = 0x80000000 | (c & 0x40000000); } };
enum HR { H0, H1 };
struct El { u32 z[8]; u16 ix; };
struct Ta { u32 z[3]; int m_12, m_16; u32 y[18]; Ar<El*> ar; };
struct Is { u32 z[10]; Ar<El*> q; };
struct Sb { u32 z[6]; Is* is; };
struct Jb { u32 a, m_4; u16 m_8; u16 b; Sb* m_12; Ta* m_16; u32 c; u16 m_24; };
HR f(Jb& s, const Jb& b, Jb& c) __asm__("xg");
HR f(Jb& s, const Jb& b, Jb& c) {
 if (s.m_16 && s.m_16->ar.gs()) { Ta* t = s.m_16; Ar<El*>& a = t->ar; const int n = a.gs(); t->m_12 += n; t->m_16 += n; s.m_24 = (u16)n; s.m_8 = (u16)b.m_4; Ar<El*>& q = c.m_12->is->q;
  for (int i = 0; i < n; i++) { El* e = a[i]; e->ix = (u16)q.gs(); q.pb(e); } a.cd(); return H1; }
 if (s.m_24 > 1) { s.m_24--; s.m_8++; c.m_24 = 1; return H1; }
 return H0; }
// as .xg 00e2ace0
