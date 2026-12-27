#include "wkc2.h"
struct Bk_00a56ef8 { int m[13]; }; struct Qq_00a56ef8 { char z[20]; u32 m_20h:1, m_20:31; Bk_00a56ef8 m_24; };
struct Vt_00a56ef8 { int z[11]; int (*m_44)(void*, int, int, int, Bk_00a56ef8*, Bk_00a56ef8*, int, const char*, u32); }; extern "C" { extern const Vt_00a56ef8 g_0135441c_; }
extern "C" void*  fn_00a59c58(void*);
extern "C" Qq_00a56ef8*  fn_00a59cc8(void*);
int f_00a56ef8(Bk_00a56ef8* o, u32 b, void* x) { void* a = fn_00a59c58(x); Qq_00a56ef8* q = fn_00a59cc8(x); if (!a) return -21; if (!q) return -21; q->m_20h = 0; q->m_24 = *o; return g_0135441c_.m_44(x, 4, 134, 52, o, o, 0, 0, b); }
// as ._Z10f_00a56ef8P11Bk_00a56ef8jPv 00a56ef8
