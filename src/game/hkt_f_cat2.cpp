#include "wkc2.h"
extern "C" void* fn_00bb3234(u32 n); extern "C" void fn_00bada68(void* p);
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
struct Fb_0102e85c { u32 m_4; Fb_0102e85c(u32 r) : m_4(r) {} virtual ~Fb_0102e85c() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
int g1_0102e85c(); int g2_0102e85c();
struct Cv_0102e85c { int a, b; };
struct Cb_0102e85c : Fb_0102e85c { Cb_0102e85c(u32 r) : Fb_0102e85c(r) {} virtual ~Cb_0102e85c() {} };
struct Fc_0102e85c : Cb_0102e85c { Cv_0102e85c m_8; Fc_0102e85c(u32 r = 0) : Cb_0102e85c(r) { Li l("C"); in(l); } void in(const Li& l) { Cv_0102e85c c; c.a = g1_0102e85c(); c.b = g2_0102e85c(); m_8 = c; } virtual ~Fc_0102e85c() {} };
extern "C" unsigned long fn_0102e85c(const Fb_0102e85c** p) { if (p != 0 && *p == 0) *p = new Fc_0102e85c; return 2; }
