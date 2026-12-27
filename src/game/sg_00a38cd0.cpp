#include "wkc2.h"
struct Pp_00a38cd0 { int a, b; }; struct __attribute__((may_alias)) Pw { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp_00a38cd0& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp_00a38cd0& p) { return *(const ua*)&p; }
struct Cx_00a38cd0 { char z[1092]; int m_1092; u32 m_1096; }; struct Mg_00a38cd0 { char m_0; u8 m_1; short y; int m_4, m_8; char m_12[4]; }; struct Gv_00a38cd0 { char z[216]; u32 m_216; }; struct Gs_00a38cd0 { char z[24]; void (*m_24)(u64, int, int, const char*); }; struct Gp_00a38cd0 { char z[20]; u32 m_20; }; struct A2_00a38cd0 { int a, b; }; extern "C" { extern Gv_00a38cd0* g_01531668_; extern Gs_00a38cd0* g_01534420_; extern Gp_00a38cd0* g_014313c0_; }
extern "C" int  fn_00a37828(void*, u32, u64, u32);
int f_00a38cd0(Cx_00a38cd0* c0, int, int, volatile Mg_00a38cd0* m_c) { const Mg_00a38cd0* m = (const Mg_00a38cd0*)m_c; int p = 0; if (!c0) return -1; Cx_00a38cd0* c = (Cx_00a38cd0*)c0; Pp_00a38cd0 i; __builtin_memcpy(&i.a, &m->m_4, 4); __builtin_memcpy(&i.b, &m->m_8, 4); if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); fn_00a37828(c0, m->m_1, F2(i), g_014313c0_->m_20 ? g_014313c0_->m_20 : p); return 76; }
// as ._Z10f_00a38cd0P11Cx_00a38cd0iiPV11Mg_00a38cd0 00a38cd0
