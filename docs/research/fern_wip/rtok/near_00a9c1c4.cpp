#include "wkc2.h"
struct Sn { char z0[4]; Sn* m_4; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[71]; u8 m_289; char z290[2]; char m_292; u8 m_293; char z294[2]; u32 m_296; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };
struct G1 { u32 z[2]; Sn* m_8; u32 y; Sn* m_16; }; extern G1 g_01538b14_, g_01538a80_;
#define P(x) ((Sn*)(x))
int f(u32 o) { u32 zz0_ = o; int n = 0; Sn* s = (Sn*)g_01538b14_.m_8; Sn* e; for (e = s; s->m_8 >= 0; ) { e = s; s = (Sn*)s->m_4; *(u32*)o = (u32)e; zz0_ += 4; n++; } return n; }
// as ._Z1fj 00a9c1c4
