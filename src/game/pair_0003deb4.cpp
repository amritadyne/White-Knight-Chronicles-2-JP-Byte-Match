#include "wkc2.h"
extern "C" { static inline u32 g4(const u8* p) { u32 v = p[0] << 24 | p[1] << 16 | p[2] << 8; v |= p[3]; return v; } float fn_0003deb4(void*, const u8* p) { union { u32 u; float f; } v; v.u = g4(p); return v.f; } }
