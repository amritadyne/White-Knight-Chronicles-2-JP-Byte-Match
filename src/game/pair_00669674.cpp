#include "wkc2.h"
struct P2 { int k; u32 v; }; struct GT { int a[20]; P2 b[21]; }; struct S { char p[36]; void* w; char q[10]; short k; }; extern "C" void fn_005f49e8(void*, u32, int, int); static const GT g_011b7310 = { {2, 1, 3, 5, 6, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}, {{2, 126}, {1, 127}, {3, 128}, {5, 129}, {6, 130}, {8, 131}, {9, 132}, {11, 133}, {12, 134}, {13, 135}, {14, 136}, {15, 137}, {16, 138}, {17, 139}, {18, 140}, {19, 141}, {20, 142}, {21, 143}, {22, 144}, {23, 145}, {0, 0}} };
extern "C" {
extern "C" void fn_00669674(S* s) { if (s->k == 20) { fn_005f49e8(s->w, 146, 0, 0); return; } int k = g_011b7310.a[s->k]; for (const P2* e = g_011b7310.b; e->k; e++) if (({ u32 y_ = k; y_; }) == e->k) { fn_005f49e8(s->w, e->v, 0, 0); return; } }
}
