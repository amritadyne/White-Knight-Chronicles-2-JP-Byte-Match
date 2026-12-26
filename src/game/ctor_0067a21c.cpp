#include "wkc2.h"
extern "C" void fn_00046278(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct Tab { u32 m[16]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; m[8] = 0; m[9] = 0; m[10] = 0; m[11] = 0; m[12] = 0; m[13] = 0; m[14] = 0; m[15] = 0; } };
struct D_0067a21c : Root { char p4[32]; u32 f24; char o[76]; Tab t; u32 b4, b8; u16 bc, be; float c0, c4; u32 c8; u32 x : 2, y : 30; char s[4]; u16 d4, d6; virtual void k(); D_0067a21c(); };
D_0067a21c::D_0067a21c() { t.clear(); f24 = 0; fn_00046278(o); b4 = 0; b8 = 0; bc = 0; be = 0; c0 = 0; c4 = 0; c8 = 0; x = 0; d4 = 0; d6 = 0; }
struct D_0067a2f4 : Root { char p4[32]; u32 f24; char o[76]; Tab t; u32 b4, b8; u16 bc, be; float c0, c4; u32 c8; u32 x : 2, y : 30; char s[4]; u16 d4, d6; virtual void k(); D_0067a2f4(); };
D_0067a2f4::D_0067a2f4() { t.clear(); f24 = 0; fn_00046278(o); b4 = 0; b8 = 0; bc = 0; be = 0; c0 = 0; c4 = 0; c8 = 0; x = 0; d4 = 0; d6 = 0; }
