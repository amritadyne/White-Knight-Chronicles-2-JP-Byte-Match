#include "wkc2.h"
struct Op_00a95f74 { void (*f)(void*, float); }; struct Vt_00a95f74 { u32 z[3]; void (*m_12)(void*, float); };
struct Sn_00a95f74 { char z0[8]; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[74]; char m_292; u8 m_293; char z294[2]; union { Vt_00a95f74* m_296; }; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };
struct Ct_00a95f74 { int a, b; };
struct Gl_00a95f74 { u32 z[9]; int m_36; int m_40; u32 z2; Ct_00a95f74 c[32]; u32 y[99]; int m_696; }; extern Gl_00a95f74 g_01538b14_;
struct Gc_00a95f74 { u32 z[2]; int m_8; u32 z2[8]; char m_44[20]; int m_64, m_68; }; Gc_00a95f74 g_01538a80_;
extern int g_0141b690_[]; extern int g_0143156c_[];
extern "C" { void fn_00a92520(); void fn_00a91634(); int fn_00a9c1c4(Sn_00a95f74**); static int __attribute__((noinline)) stub_00a93740(Sn_00a95f74**) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } int fn_00a94ce8(int, void*, void*, void*, void*); int fn_00bc97a0(const void*, const void*); void fn_00a96130(void*); void fn_00a96398(Sn_00a95f74*); int fn_00a9614c(void*, Sn_00a95f74*, const char*); void fn_00a9db64(Sn_00a95f74*, int); int fn_00a93bb8(int, const char*); int fn_00aa5d44(int, const char*, int, const char*, ...); void fn_00aa032c(Sn_00a95f74*, int); }
int f_00a95f74(const void* a) { fn_00a92520(); Sn_00a95f74** b = (Sn_00a95f74**)__builtin_alloca(g_01538a80_.m_8 * 4); int n = stub_00a93740(b); fn_00a91634(); for (int i = 0; i < n; i++) { Sn_00a95f74* s = *b++; if (s->m_24 != 0) if (fn_00bc97a0(s->m_24, a) == 0) return s->m_8; } return 0; }
// as ._Z10f_00a95f74PKv 00a95f74
