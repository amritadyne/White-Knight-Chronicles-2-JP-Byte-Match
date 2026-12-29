#include "wkc2.h"
struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); }; extern "C" void fn_00c13090(void*, K, void*) throw(); struct M2 { u32 z[4]; ~M2() __asm__("fn_0028b3d0"); };
struct D_00294508 { char p[128]; M2 m; char q[4276]; void* k[6]; ~D_00294508(); };
D_00294508::~D_00294508() { fn_00c13090(k[0], K(11), k[0]); fn_00c13090(k[1], K(11), k[1]); fn_00c13090(k[2], K(11), k[2]); fn_00c13090(k[3], K(11), k[3]); fn_00c13090(k[5], K(11), k[5]); fn_00c13090(k[4], K(11), k[4]); }
