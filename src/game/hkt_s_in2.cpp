#include "wkc2.h"
#include "wkc2_xstring.h"
struct Lc { char p[44]; char* a; char* b; char* c; char p2[8]; char* d; char* e; };
extern "C" Lc* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv { int a, b; Cv() { a = fn_00b95b68(); b = fn_00b97b68(); } };
struct Li { Cv gc() const { return Cv(); } const char* gr(const Lc* p) const { return p->b; } const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; } };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mk(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
static inline char* mk2(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; const char* s = p; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk3(const char* const& p, char*, const Cv& c) { const char* s = p; u32 n = fn_00b93984(s) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk4(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; const char* s = p; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char mc(char c, char*, const Cv&) { return c; }
struct Tb { u32 q0; char* a; u32 q1[2]; char* b; };
extern "C" Tb* fn_00bbe51c();
struct L2 { const char* ga() const { return fn_00bbe51c()->a; } const char* gb() const { return fn_00bbe51c()->b; } u32 gc() const { return 2; } Cv gv() const { return Cv(); } };
struct Np_01049ff0 { void* v; u32 r; char* m_8; char* m_12; int m_16; Cv m_20; void tidy() { if (m_8) fn_00bada44(m_8); if (m_12) fn_00bada44(m_12); } void init(const L2& l); };
void Np_01049ff0::init(const L2& l) {
  m_20 = Cv(); m_8 = 0; m_12 = 0;
  try { m_8 = mk(l.ga(), (char*)0, m_20); m_12 = mk(l.gb(), (char*)0, m_20); } catch (...) { tidy(); throw; }
  m_16 = l.gc();
}
