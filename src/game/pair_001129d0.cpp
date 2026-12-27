#include "wkc2.h"
struct X { int a, b, c, d; }; struct E { const char* n; int k; int a; int v; }; struct L { E e[2]; X x; }; extern "C" { extern X g_014a54cc; u8 fn_0007a2cc(char*, const char*, void*, int, int, int, int, int); }
extern "C" int fn_001129d0(char* s, int a, int b) { if (!s) return 0; L l; l.e[0].k = 6; l.e[0].n = "RoomId"; l.e[0].v = a; l.e[0].a = 0; l.e[1].n = "GuildId"; l.e[1].k = 7; l.e[1].a = 0; l.e[1].v = b; l.x = g_014a54cc; return fn_0007a2cc(s, "WK2_GUILDRM{RoomId:02}_{GuildId:010}", &l, 0, 0, 123, 125, 58);}
