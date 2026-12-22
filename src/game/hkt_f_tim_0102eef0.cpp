#include "wkc2.h"
struct T84 { u32 x[21]; };
extern "C" void fn_00bada68(void*);
struct L2_0102eef0 { u32 h; T84 t; char r[56]; L2_0102eef0(const char* s) __asm__("fn_00bb247c"); ~L2_0102eef0() __asm__("fn_00bb0f00"); T84 get() const { return t; } };
extern "C" const T84* fn_00bbe51c();
struct Fb_0102eef0 { u32 m_4; Fb_0102eef0(u32 r) : m_4(r) {} virtual ~Fb_0102eef0() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
int g1_0102eef0(); int g2_0102eef0();
struct Cv_0102eef0 { int a, b; };
static inline Cv_0102eef0 gc_0102eef0() { Cv_0102eef0 c; c.a = g1_0102eef0(); c.b = g2_0102eef0(); return c; }
struct Fc_0102eef0 : Fb_0102eef0 { T84 m_8; Cv_0102eef0 m_92; Fc_0102eef0(u32 r = 0) : Fb_0102eef0(r), m_8(*fn_00bbe51c()) { L2_0102eef0 l("C"); in(l); } void in(const L2_0102eef0& l) { m_92 = gc_0102eef0(); m_8 = l.get(); } virtual ~Fc_0102eef0() {} };
extern "C" unsigned long fn_0102eef0(const Fb_0102eef0** p) { if (p != 0 && *p == 0) *p = new Fc_0102eef0; return 5; }
