// flags: -O2
#include "wkc2.h"
struct Ob { u32 z0[5]; char* m_20; u32 z1[11]; u16* m_68; u32 z2[7]; int m_100; u32 z3[10]; u32 m_144; u32 m_148, m_152; };
struct Rq { u32 z0[6]; int m_24; int m_28; u32 y[9]; char m_68[4]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
struct By16 { char c[16]; } ; struct Rs { u32 z0[6]; float* m_24; char s[17]; }; struct By17 { char c[17]; };
extern const Tf g_y; extern "C" int fn_00bcdc70(const void*, const void*); extern "C" void* fn_00bc8af0(void*, const void*, u32);extern "C" { int fn_00a2c72c(void*);  }

extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf { const u16 m_0, m_4, y[8]; const u16 m_40, m_44, m_48, m_52, x[7]; };
int f(void* a0_0_0_0_0_0_, int b0_0_0_0_0_, int c0_0_0_0_0_, Rq* p0_0_0_0_0_0_0_0_0_0_0_) { int c0_0_0_0_ = c0_0_0_0_0_; Rq* p0_0_0_0_0_0_0_0_0_0_ = p0_0_0_0_0_0_0_0_0_0_0_; void* a0_0_0_0_0_ = a0_0_0_0_0_0_; Rq* p0_0_0_0_0_0_0_0_0_ = p0_0_0_0_0_0_0_0_0_0_; u16 b0_0_0_0_ = b0_0_0_0_0_; u32 h50045_ = (u32)(a0_0_0_0_0_); u16 h50022_ = (u32)(((void*)h50045_)); Rq* p0_0_0_0_0_0_0_0_ = p0_0_0_0_0_0_0_0_0_; Rq* p0_0_0_0_0_0_0_ = p0_0_0_0_0_0_0_0_; int b0_0_0_ = b0_0_0_0_; void* a0_0_ = ((void*)h50022_); int c0_0_0_ = c0_0_0_0_; Rq* p0_0_0_0_0_0_ = p0_0_0_0_0_0_0_; Rq* p0_0_0_0_0_ = p0_0_0_0_0_0_; bool c0_0_ = c0_0_0_; u16 b0_0_ = b0_0_0_; Rq* p0_0_0_0_ = p0_0_0_0_0_; Rq* p0_0_0_ = p0_0_0_0_; void* a0_ = a0_0_; u8 b0_ = b0_0_; const u8 c0_ = c0_0_; Rq* p0_0_ = p0_0_0_; void* a = a0_; const u8 c = c0_; Rq* p0_ = p0_0_; u32 b = b0_; Rq* p = p0_; u32 h49996_ = (u32)p; u32 h49919_ = (u32)((Rq*)h49996_); int h49897_ = (u32)((Rq*)h49919_); u32 h49866_ = (u32)((Rq*)h49897_); Ob* e; Ob* d; u32 t[14]; int r; if (0 == p->m_24) { r = fn_00a59fdc(a, t, &d, &e, 0); if (r != 0) return -1; if (0 == e) return -1; __builtin_memcpy(e, ((Rs*)((Rq*)h49919_))->s, 17); } g_y.f(a, ((Rq*)h49866_), ((Rq*)h49866_), (char*)((Rq*)h49866_) + 24, 1, 0); return 48; }
// as ._Z1fPviiP2Rq 00a6beac
