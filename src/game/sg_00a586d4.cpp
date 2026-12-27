#include "wkc2.h"
struct Er_00a586d4 { int a; u32 b; }; extern const Er_00a586d4 g_011bcd5c_[560]; const Er_00a586d4 g_011bcd5c_[560] = {{1}};
u32 f_00a586d4(int r) { if (r < 0) { for (u32 i = 0; i < 560; i++) { if (g_011bcd5c_[i].a == r) return g_011bcd5c_[i].b; } return 100; } return 0; }
// as ._Z10f_00a586d4i 00a586d4
