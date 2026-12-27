extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" u32 fn_0105ab08(u32);
enum E { E1 = 129, E2 = 174 };
static inline bool cm(u8 f) { return f >= 134 && f <= 136; }
static inline bool cm2(u8 f) { switch (f) { case 134: case 135: case 136: return true; } return false; }
u32 f_00b777dc(u32 w, u8 fmt, bool t, bool a) { u32 r; if (fmt >= 134 && fmt <= 136) { u32 b = (w + 3) / 4; u32 k = 0; if (fmt == 134) k = 8; else if (fmt == 135) k = 16; else if (fmt == 136) k = 16; r = b * k; } else { switch (fmt) { case 130: case 131: case 132: case 139: case 143: case 146: case 147: case 148: case 151: case 152: case 153: case 157: r = w * 2; break; case 133: case 144: case 145: case 149: case 156: case 158: case 159: case 173: case 174: r = w * 4; break; case 154: r = w * 8; break; case 155: r = w * 16; break; case 129: r = w; break; default: r = 0; } } if (t) return fn_0105ab08(r); if (a) return (r + 63) & ~63; return r; }
// as ._Z10f_00b777dcjhbb 00b777dc
