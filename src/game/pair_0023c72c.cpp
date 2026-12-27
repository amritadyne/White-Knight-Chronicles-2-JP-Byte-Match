#include "wkc2.h"
#include "wkc2.h"
extern "C" { u32 fn_0022ebf4(u8); float fn_00158264(void*); }
extern "C" float fn_0023c72c(void* h, u8 k) { u8 q = k - 8; if ((fn_0022ebf4(k) & 0x200)) { if (h) { float x = 1.0f / fn_00158264(h); return x > 1.5f ? 1.5f : x; } return 1.0f; } if (q <= 1) return 1.5f; return 1.0f;}
