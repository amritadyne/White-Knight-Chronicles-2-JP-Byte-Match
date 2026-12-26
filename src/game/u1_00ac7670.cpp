extern "C" void stub_any();
#include "wkc2.h"
static inline u32 g16(const void* p) { const u8* d = (const u8*)p; return (d[1] << 8) + d[0]; }
u32 f_00ac7670(const char* d, u32 len) { u32 h = len, t; if (len <= 0 || d == 0) return 0; int rem = len & 3; len >>= 2; for (; len > 0; len--) { h += g16(d); t = (g16(d + 2) << 11) ^ h; h = (h << 16) ^ t; d += 4; h += h >> 11; } switch (rem) { case 3: h += g16(d); h ^= h << 16; h ^= d[2] << 18; h += h >> 11; break; case 2: h += g16(d); h ^= h << 11; h += h >> 17; break; case 1: h += *d; h ^= h << 10; h += h >> 1; } h ^= h << 3; h += h >> 5; h ^= h << 2; h += h >> 15; h ^= h << 10; return h; }
// as ._Z10f_00ac7670PKcj 00ac7670
