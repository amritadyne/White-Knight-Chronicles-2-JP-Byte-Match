#include "wkc2.h"
extern "C" {
struct Bs { u32 w[128]; };
struct Bi { int w[128]; };
u32 fn_00a26a58(Bi* p) { if (p->w[0] != 1) return 0; for (int i = 1; i < 128; i++) { if (p->w[i] != 0) return 0; } return 1; }
u32 fn_00a26bb8(Bs* p, u32 k) { u32 m = 1; u32 w; w = k >> 5; k = k - w * 32; m = m << k; return (p->w[w] & m) ? 1 : 0; }
void fn_00a26670(const u8* s, u32* d, u32 n) { d += n / 4; for (u32 i = 0; i < n; i += 4) { d--; *d = (u32)*s << 24; s++; *d += *s << 16; s++; *d += *s << 8; s++; *d += *s; s++; } }
void fn_00a267d0(const u32* s, u8* d, u32 n) { s += n / 4; for (u32 i = 0; i < n; i += 4) { s--; *d = *s >> 24; d++; *d = *s >> 16; d++; *d = *s >> 8; d++; *d = *s; d++; } }
}
