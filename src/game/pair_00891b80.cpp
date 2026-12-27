#include "wkc2.h"
extern "C" float fn_00a77ccc(float, float); extern "C" float fn_00a77d6c(float, float); extern "C" void fn_00bc83e0(void*, void*, void*, int, u16);
extern "C" void fn_00891b80(void* z, void* a, void* b, void* c, float f) { float v = fn_00a77d6c(fn_00a77ccc(f, 0.0f), 1.0f); fn_00bc83e0(a, b, c, 0, (u16)(v * 148.0f)); }
