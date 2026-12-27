#include "wkc2.h"
struct P4 { void* p; }; extern "C" void* fn_00bc37e0(void*, void*, u32, int); 
extern "C" typedef void* QQ; extern "C" QQ fn_001660f4(P4 p, int k, void* a) { fn_00bc37e0(p.p, a, k == 24 ? 7 : 4, 128); return *(QQ*)&p; }
