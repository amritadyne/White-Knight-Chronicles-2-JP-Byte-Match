// flags: -O2
#include "wkc2.h"
union B8 { u64 v; struct { u32 x, y; }; u8 b[8]; }; struct Dx { char z[64]; B8 m_64; };
struct Cb { u32 m_0, m_4; u32* p; void w(const int& a, const u32 b) { p[0] = a; p[1] = b; p += 2; } };
static inline void cv(void* a, const void* b) { int h87979_ = (u32)a; const u8* v = (const u8*)b; const u32 h87815_ = (u32)v; int h87803_ = (u32)((u8*)((void*)h87979_)); ((u8*)h87803_)[0] = v[0]; ((u8*)h87803_)[1] = v[1]; ((u8*)h87803_)[2] = v[2]; ((u8*)h87803_)[3] = v[3]; ((u8*)h87803_)[4] = v[4]; ((u8*)h87803_)[5] = ((const u8*)h87815_)[5]; ((u8*)h87803_)[6] = v[6]; ((u8*)h87803_)[7] = v[7]; }
void f(Dx* d, Cb* c, B8* v) { u32 h88342_ = (u32)v; u32 h88268_ = (u32)((B8*)h88342_); u32 h88254_ = (u32)((B8*)h88268_); const int h88226_ = (u32)d; int h88097_ = (u32)((Dx*)h88226_); u32 h88213_ = (u32)((B8*)h88268_); int h87938_ = (u32)((B8*)h88254_); int h87899_ = (u32)((Dx*)h88226_); u32 h87887_ = (u32)((B8*)h87938_); const u32 h87875_ = (u32)c; B8 u; cv(&u, ((B8*)h87887_)); if (((Dx*)h87899_)->m_64.v == u.v) return; ((Dx*)h88097_)->m_64.v = u.v; u32 x = ((B8*)h88213_)->x, y = ((B8*)h88254_)->y; ((Cb*)h87875_)->w(0x4031c, x); ((Cb*)h87875_)->w(0x4037c, y); }
// as ._Z1fP2DxP2CbP2B8 00b45d0c
