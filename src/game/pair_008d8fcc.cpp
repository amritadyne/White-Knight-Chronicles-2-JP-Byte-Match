#include "wkc2.h"
struct W { char p[404]; u32 h; }; extern "C" void fn_00bc8110(W*, u32, u32, int, int);
extern "C" {
extern "C" void fn_008d8fcc(const W* w_) { W* w = (W*)w_; int t[9] = {2, 7, 8, 9, 10, 11, 252, 268, -1}; if (!w) return; u32 h = w->h; for (int* p = t; *p >= 0; p++) fn_00bc8110(w, h, *p, 1, 0); }
}
