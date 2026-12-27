extern "C" void stub_any();
#include "wkc2.h"
struct SG_00ac7ac8 { u32 z[17]; bool b; }; extern SG_00ac7ac8 sg __asm__("lbl_0141c5d8"); extern bool G __asm__("lbl_0153d200");
extern "C" void fn_00ac88f0();
extern "C" void fn_00ac9f48();
extern "C" void fn_00adab14();
extern "C" void fn_00bc80a0(void*, int, u32);
extern "C" void fn_00adea8c(const char*, ...);
void f_00ac7ac8() { if (G) { fn_00ac88f0(); fn_00ac9f48(); fn_00adab14(); if (!sg.b) fn_00adea8c("FIOS %s terminated\n", "1.3.2"); fn_00bc80a0(&sg, 0, 68); G = false; } }
// as ._Z10f_00ac7ac8v 00ac7ac8
