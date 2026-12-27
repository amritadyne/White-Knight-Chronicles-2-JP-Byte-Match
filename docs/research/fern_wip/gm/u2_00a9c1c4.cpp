#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
typedef long long s64; struct Sn : Nd { int m_12; u8 m_16, m_17; short m_18; int m_20; int m_24; u32 z28; short m_32; char z34[2]; short m_36, m_38, m_40, m_42, m_44, m_46; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[70]; u8 m_288, m_289; char z290[2]; char m_292; u8 m_293; char z294[2]; u32 m_296; const char* m_300; char z304[60]; char m_364[21]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; char z408[132]; int m_540; s64 m_544; char z552[12]; u8 m_564[12]; };
struct Gs { int z0; Nd m_4; char z12[20]; Sn* m_36; int m_40; }; extern Gs g_01538b14_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { int fn_00aa5d44(u32, const char*, int, const char*, ...); Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int, int); int fn_00a88508(int); void fn_00a92520(); void fn_00a91634(); int fn_00a94ce8(int*, const char*, int*, int*, int*); }
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
int f(Sn** o) { int n = 0; for (Sn* s = nxt<Sn>(&g_01538b14_.m_4); s; s = nxt<Sn>(s)) { o[n] = s; n++; } return n; }
// as ._Z1fPP2Sn 00a9c1c4
