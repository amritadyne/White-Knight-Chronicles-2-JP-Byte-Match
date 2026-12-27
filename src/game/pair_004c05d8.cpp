#include "wkc2.h"
struct G { int z[5]; void* a; int y[6]; void* b; }; extern G* g_004c05d8_0; extern "C" void fn_00bc7700(void*); extern "C" void fn_00bc7710(void*);
extern "C" void fn_004c05d8() { if (g_004c05d8_0->a) fn_00bc7700(g_004c05d8_0->a); if (g_004c05d8_0->b) fn_00bc7710(g_004c05d8_0->b); }
