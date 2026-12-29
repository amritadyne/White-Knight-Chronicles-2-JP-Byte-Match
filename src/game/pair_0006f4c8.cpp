#include "wkc2.h"
struct MT { u32 m[624]; int i; void sd(u32 s) { m[0] = s; for (i = 1; i < 624; i++) { m[i] = (1812433253U * (m[i - 1] ^ (m[i - 1] >> 30)) + i); m[i] &= 0xffffffffU; } } }; extern MT g_0141d558; inline void sg(u32 s) { g_0141d558.sd(s); }
struct LK { u32 k[6]; }; struct GM { MT st[16]; u16 h40000[9]; u16 h40018; volatile u8 b40020; LK l[16]; LK all; LK* at(u32 i) { return &l[i]; } }; GM g_0149b3d8;
extern "C" { void* fn_00bc2ee0(void*, const void*, unsigned long); void fn_0105af08(void*, int); void fn_0105af28(void*); }
inline void lk(void* p) { fn_0105af08(p, 0); } extern "C" int fn_0006f4c8(u32 s, u32 i) { if (i > 15) return 0; LK* ll = g_0149b3d8.l; if (g_0149b3d8.b40020) fn_0105af08(&g_0149b3d8.all, 0); if (g_0149b3d8.b40020) fn_0105af08((char*)&g_0149b3d8.l + i * 24, 0); sg(s); fn_00bc2ee0(&g_0149b3d8.st[i], &g_0141d558, 2500); if (g_0149b3d8.b40020) fn_0105af28(ll + i); if (g_0149b3d8.b40020) fn_0105af28(&g_0149b3d8.all); return 1; }
