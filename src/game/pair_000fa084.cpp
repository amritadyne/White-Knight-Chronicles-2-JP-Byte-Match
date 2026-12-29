#include "wkc2.h"
static inline bool bw_(bool x) { return x; }


extern "C" {
static inline int b1(int a) { return 1 << ((a - 1) & 15); } static inline u32 b2(u32 a) { return 1 << ((a - 1) % 16); } int fn_000fa084(int a, int b, int m) { u32 l = 0xffff; if (bw_(m != 1 )&& a > 0) l = b1(a); int h = 0xffff0000; if (m != 2 && b > 0) h = b1(b) << 16; return l | h; } }