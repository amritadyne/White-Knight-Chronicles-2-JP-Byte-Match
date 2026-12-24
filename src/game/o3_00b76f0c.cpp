extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
extern "C" void stub_any();
template <class T_00b76f0c> static inline const T_00b76f0c& mx(const T_00b76f0c& a, const T_00b76f0c& b) { return a < b ? b : a; }
static inline bool cm(u8 f) { return f >= 134 && f <= 136; }
static inline bool cm2(u8 f) { switch (f) { case 134: case 135: case 136: return true; } return false; }
static inline u32 bs(u8 f) { switch (f) { case 134: return 8; case 135: return 16; case 136: return 16; } return 0; }
static inline u32 bs2(u8 f) { if (f == 134) return 8; else if (f == 135) return 16; else if (f == 136) return 16; return 0; }
static inline u32 bs3(u8 f) { if (f == 136) return 16; if (f == 135) return 16; if (f == 134) return 8; return 0; }
static inline u32 bs4(u8 f) { return f == 134 ? 8 : f == 135 ? 16 : f == 136 ? 16 : 0; }
static inline u32 cz(u32 w, u32 h, u8 f) { return (((w + 3) / 4)) * (((h + 3) / 4)) * bs4(f); }
static inline u32 sz(u32 w, u32 h, u8 f, u32 k) { u32 e = cz(w, h, f); if (cm(f)) return e; return k * (w * h); }
static inline u32 bp(u8 f) { switch (f) { case 130: case 131: case 132: case 139: case 143: case 146: case 147: case 148: case 151: case 152: case 153: case 157: return 2; case 133: case 144: case 145: case 149: case 156: case 158: case 159: case 173: case 174: return 4; case 154: return 8; case 155: return 16; case 129: return 1; } return 0; }
u32 f_00b76f0c(u32 w, u32 h, u8 n, u8 fmt, bool s) { if (s) return 0; u32 t = 0; u32 k = bp(fmt); if (n > 1) for (u32 i = 1; i < n; i++) { w = mx(1u, w >> 1); h = mx(1u, h >> 1); if ((fmt >= 134 && fmt <= 136)) { t += cz(w, h, fmt); } else { t += k * (w * h); } } return t; }
// as ._Z10f_00b76f0cjjhhb 00b76f0c
