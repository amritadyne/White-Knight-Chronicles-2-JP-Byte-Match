#include "wkc2.h"
struct S { u32 h; }; extern "C" { int fn_009c86a0(u32, int); int fn_009c83a8(u32, int, int*); int fn_009c82f0(u32, int, float*); int fn_009c8260(u32, int, u32*);
extern "C" float fn_00a024e4(S* s, int k) { int a; float b; u32 c; switch (fn_009c86a0(s->h, k)) { case 0x05000002: fn_009c83a8(s->h, k, &a); return a; case 0x05000004: fn_009c82f0(s->h, k, &b); return b; case 0x01000008: fn_009c8260(s->h, k, &c); return c; } return 0.0f; } }
