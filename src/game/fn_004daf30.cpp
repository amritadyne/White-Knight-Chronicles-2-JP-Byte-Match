#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
extern "C" u32 g_01418260;
struct A { Ref<2> r; u32 f4; u32 f8; float f12; float f16; float f20; float f24; char p28[4]; u32 f32; float f36; u16 f40; bool f42; };
extern "C" void fn_004daf30(A* t) { t->r = Ref<2>();
t->f12=0;
t->f16=20;
t->f20=5;
t->f24=10;
t->f36=1;
t->f32=g_01418260;
t->f40=48;
t->f42=1;
t->f4=0;
t->f8=0;
}
