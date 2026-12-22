#include "wkc2.h"
extern "C" void* fn_00bb3234(u32 n); extern "C" void fn_00bada68(void* p);
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
struct Fb_01042d88 { u32 m_4; Fb_01042d88(u32 r) : m_4(r) {} virtual ~Fb_01042d88() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
int g1_01042d88(); int g2_01042d88();
struct Cv_01042d88 { int a, b; };
struct Cb_01042d88 : Fb_01042d88 { Cb_01042d88(u32 r) : Fb_01042d88(r) {} virtual ~Cb_01042d88() {} };
typedef const char* G1; typedef const char* G2;
extern G2 ga_01042d88, gb_01042d88, gc_01042d88;
struct Fc_01042d88 : Cb_01042d88 { G1 m_8, m_12, m_16; u32 m_20; Fc_01042d88(u32 r = 0) : Cb_01042d88(r) { Li l("C"); in(l); } void in(const Li& l) { 
G1 v8 = ga_01042d88; G1 v12 = gb_01042d88; G1 v16 = gc_01042d88; m_20 = 0; m_12 = v12; m_16 = v16; m_8 = v8; } virtual ~Fc_01042d88() {} };
extern "C" unsigned long fn_01042d88(const Fb_01042d88** p) { if (p != 0 && *p == 0) *p = new Fc_01042d88; return 2; }
