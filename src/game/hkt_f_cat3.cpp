#include "wkc2.h"
extern "C" void* fn_00bb3234(u32 n); extern "C" void fn_00bada68(void* p);
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
struct Fb_0102be94 { u32 m_4; Fb_0102be94(u32 r) : m_4(r) {} virtual ~Fb_0102be94() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
int g1_0102be94(); int g2_0102be94();
struct Cv_0102be94 { int a, b; };
struct Cb_0102be94 : Fb_0102be94 { Cb_0102be94(u32 r) : Fb_0102be94(r) {} virtual ~Cb_0102be94() {} };
struct Fc_0102be94 : Cb_0102be94 { Fc_0102be94(u32 r = 0) : Cb_0102be94(r) { Li l("C"); in(l); } void in(const Li& l) {} virtual ~Fc_0102be94() {} };
extern "C" unsigned long fn_0102be94(const Fb_0102be94** p) { if (p != 0 && *p == 0) *p = new Fc_0102be94; return 6; }
struct Fb_01049b80 { u32 m_4; Fb_01049b80(u32 r) : m_4(r) {} virtual ~Fb_01049b80() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
int g1_01049b80(); int g2_01049b80();
struct Cv_01049b80 { int a, b; };
struct Cb_01049b80 : Fb_01049b80 { Cb_01049b80(u32 r) : Fb_01049b80(r) {} virtual ~Cb_01049b80() {} };
struct Fc_01049b80 : Cb_01049b80 { Fc_01049b80(u32 r = 0) : Cb_01049b80(r) { Li l("C"); in(l); } void in(const Li& l) {} virtual ~Fc_01049b80() {} };
extern "C" unsigned long fn_01049b80(const Fb_01049b80** p) { if (p != 0 && *p == 0) *p = new Fc_01049b80; return 6; }
