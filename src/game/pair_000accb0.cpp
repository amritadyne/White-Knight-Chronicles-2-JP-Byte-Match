#include "wkc2.h"
struct F9 { u32 w; }; inline u32 mk(int x, int y, int z) { return (x << 5) | (z << 16) | (y << 10) | 23; } inline u32 mk3(int z, int x, int y) { return ((x + 1) << 5) | ((z + 2) << 16) | ((y + 1) << 10) | 23; } inline u32 mk2(int a, int b) { int p = a / 30; int x = a - p * 30; int y = b - b / 30 * 30; return ((x + 1) << 5) | ((p + 2) << 16) | ((y + 1) << 10) | 23; }
struct G { char p[80]; int k80; }; extern G g_014a5444; struct S { char p0[8]; void* k8; char p1[30]; char k42; u32 k44; char p2[184]; u8 k232; };
extern "C" { void fn_00bc3fc0(S*, int, int, int); void fn_00bc4100(void*, S*, int, int); }
extern "C" int fn_000accb0(S* s, int a, int b) { u32 v = ((a % 30 + 1) << 5) | ((b % 30 + 1) << 10) | ((a / 30 + 2) << 16) | 23; if (s->k232 != 4 && s->k42 == g_014a5444.k80 && s->k44 == v) return 0; fn_00bc3fc0(s, 1, 1, 0); s->k42 = g_014a5444.k80; s->k44 = v; if (s->k8) fn_00bc4100(s->k8, s, 0, 1); return 1; }
