#include "wkc2.h"
struct K256; struct EE { char p[256]; K256* k256; };struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; char q[8]; struct K120* k120; }; extern W1* g_014a54b8;
struct S;
extern "C" static u16 __attribute__((noinline)) stub_00629970(S* p0, u16 p1) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" u8 fn_0041d4e8(K256*);
extern "C" u8 fn_0041d38c(K256*);
extern "C" u8 fn_0041d3b0(K256*);
extern "C" u8 fn_0041d59c(K256*);
extern "C" u8 fn_0041d50c(K256*);
extern "C" u8 fn_0041d4c4(K256*);
extern "C" u8 fn_0041d5e4(K256*);
extern "C" u8 fn_0041d5c0(K256*);
extern "C" u8 fn_0041dd10(K256*);
extern "C" u8 fn_0041dd34(K256*);
extern "C" u8 fn_0041dcc8(K256*);
extern "C" u8 fn_0041dcec(K256*);
extern "C" u8 fn_0041dd58(K256*);
extern "C" u8 fn_0041dd7c(K256*);
extern "C" u8 fn_0041dc80(K256*);
extern "C" int fn_00629ea4(S* s, u16 a) { E8* w = g_014a54b8->k108; if (!w) return 0; EE* e = w->k8; if (!e) return 0; K256* k = e->k256; if (!k) return 0; switch (stub_00629970(s, a)) { case 0: return fn_0041d4e8(k); case 1: return fn_0041d38c(k); case 2: return fn_0041d3b0(k); case 3: return fn_0041d59c(k); case 5: return fn_0041d50c(k); case 6: return fn_0041d4c4(k); case 7: return fn_0041d5e4(k); case 8: return fn_0041d5c0(k); case 9: return fn_0041dd10(k); case 10: return fn_0041dd34(k); case 11: return fn_0041dcc8(k); case 12: return fn_0041dcec(k); case 13: return fn_0041dd58(k); case 14: return fn_0041dd7c(k); case 7877: return fn_0041dc80(k); } return 0; }
