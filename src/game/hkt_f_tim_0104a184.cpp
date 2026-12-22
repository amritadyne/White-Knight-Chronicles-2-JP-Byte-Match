#include "wkc2.h"
struct T84 { u32 x[21]; };
extern "C" void fn_00bada68(void*);
struct L2_0104a184 { u32 h; T84 t; char r[56]; L2_0104a184(const char* s) __asm__("fn_00bb247c"); ~L2_0104a184() __asm__("fn_00bb0f00"); T84 get() const { return t; } };
extern "C" const T84* fn_00bbe51c();
struct Fb_0104a184 { u32 m_4; Fb_0104a184(u32 r) : m_4(r) {} virtual ~Fb_0104a184() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
int g1_0104a184(); int g2_0104a184();
struct Cv_0104a184 { int a, b; };
static inline Cv_0104a184 gc_0104a184() { Cv_0104a184 c; c.a = g1_0104a184(); c.b = g2_0104a184(); return c; }
struct Fc_0104a184 : Fb_0104a184 { T84 m_8; Cv_0104a184 m_92; Fc_0104a184(u32 r = 0) : Fb_0104a184(r), m_8(*fn_00bbe51c()) { L2_0104a184 l("C"); in(l); } void in(const L2_0104a184& l) { m_92 = gc_0104a184(); m_8 = l.get(); } virtual ~Fc_0104a184() {} };
extern "C" unsigned long fn_0104a184(const Fb_0104a184** p) { if (p != 0 && *p == 0) *p = new Fc_0104a184; return 5; }
