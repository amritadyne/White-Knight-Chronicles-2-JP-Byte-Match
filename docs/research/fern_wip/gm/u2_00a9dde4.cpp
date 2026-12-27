#include "wkc2.h"
struct Op { void (*f)(void*, float); }; struct Vt { u32 z[3]; void (*m_12)(void*, float); };
struct Sn { char z0[8]; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[74]; char m_292; u8 m_293; char z294[2]; union { Vt* m_296; }; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };
struct Ct { int a, b; };
struct Gl { u32 z[9]; int m_36; int m_40; u32 z2; Ct c[32]; u32 y[99]; int m_696; }; Gl g_01538b14_;
struct Gc { u32 z[2]; int m_8; u32 z2[8]; char m_44[20]; int m_64, m_68; }; Gc g_01538a80_;
extern int g_0141b690_[]; extern int g_0143156c_[];
extern "C" { void fn_00a92520(); void fn_00a91634(); int fn_00a9c1c4(Sn**); int fn_00a93740(Sn**); int fn_00a94ce8(int, void*, void*, void*, void*); int fn_00bc97a0(const void*, const void*); void fn_00a96130(void*); void fn_00a96398(Sn*); int fn_00a9614c(void*, Sn*, const char*); void fn_00a9db64(Sn*, int); int fn_00a93bb8(int, const char*); int fn_00aa5d44(u32, const char*, int, const char*, ...); void fn_00aa032c(Sn*, int); }
void f(int k, int v) {  if ((u32)k > 31) { if (1 & g_0141b690_[0]) fn_00aa5d44((u32)g_0143156c_[0], "sgxsnd.c", 3261, "out of category range (%d)", k); } else { int w = -4096; if (v > -4097) { w = v; if (v > 4096) w = 4096; } Ct* c = &g_01538b14_.c[k]; if (c->b != w) { g_01538b14_.c[k].b = w; fn_00a92520(); Sn** b = (Sn**)__builtin_alloca(g_01538b14_.m_40 * 4); int n = fn_00a9c1c4(b); fn_00a91634(); for (int i = 0; i < n; i++) { Sn* s = b[i]; if (s->m_32 == k) fn_00a9db64(s, 1); } } }  }
// as ._Z1fii 00a9dde4
