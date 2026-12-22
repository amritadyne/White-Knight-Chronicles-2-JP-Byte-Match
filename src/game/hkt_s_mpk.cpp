#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv { int a, b; }; static inline Cv mcv() { Cv c; c.a = fn_00b95b68(); c.b = fn_00b97b68(); return c; }
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mk(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
static inline char* mk2(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; const char* s = p; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk3(const char* const& p, char*, const Cv& c) { const char* s = p; u32 n = fn_00b93984(s) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk4(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; const char* s = p; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char mc(char c, char*, const Cv&) { return c; }
struct Tb { u32 q0; char* a; u32 q1[2]; char* b; };
extern "C" Tb* fn_00bbe51c();
struct L2 { char q[144]; L2(const char* s) __asm__("fn_00bb247c"); ~L2() __asm__("fn_00bb0f00"); const char* ga() const { return fn_00bbe51c()->a; } const char* gb() const { return fn_00bbe51c()->b; } u32 gc() const { return 2; } Cv gv() const { return mcv(); } };

struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} };
struct Fc_0104a334 : B0 { char* m_8; char* m_12; int m_16; Cv m_20; void tidy() { if (m_8) fn_00bada44(m_8); if (m_12) fn_00bada44(m_12); } virtual ~Fc_0104a334() { tidy(); }
  Fc_0104a334(u32 r = 0) : B0(r) { L2 l("C"); init(l); }
  void init(const L2& l) { m_20 = l.gv(); m_8 = 0; m_12 = 0;
  try { m_8 = mk(l.ga(), (char*)0, m_20); m_12 = mk(l.gb(), (char*)0, m_20); } catch (...) { tidy(); throw; }
  m_16 = l.gc(); } };
extern "C" unsigned long fn_0104a334(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_0104a334; return 5; }
