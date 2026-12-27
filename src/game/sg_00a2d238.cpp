#include "wkc2.h"
enum Er { E0, E3 = 3 }; struct S35_00a2d238 { char c[35]; }; struct Pk_00a2d238 { char c[35]; } __attribute__((packed)); struct Sv_00a2d238 { volatile char c[35]; };
extern const char g_build_time_[35];
Er f_00a2d238(char* a) { if (a == 0) return E3; __builtin_memcpy(a, &g_build_time_, 35); return E0; }
// as ._Z10f_00a2d238Pc 00a2d238
