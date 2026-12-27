#include "wkc2.h"
struct E { int z[2]; u32 k; u32 a : 17; bool f : 1; u32 b : 14; }; extern "C" void* fn_00034814(u32, u8, const char*, int); 
extern "C" void* fn_00491a98(void* s, E* e, u8 a, int b) { if (e) { if (b || e->f) return fn_00034814(e->k, a, "", 0); } return 0; }
