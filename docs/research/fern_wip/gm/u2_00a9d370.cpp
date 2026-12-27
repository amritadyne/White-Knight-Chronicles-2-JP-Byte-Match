#include "wkc2.h"
struct Sn { char z0[4]; Sn* m_4; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[71]; u8 m_289; char z290[2]; char m_292; u8 m_293; char z294[2]; u32 m_296; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };
extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); int fn_00a9c3ac(int); void fn_00a9d480(int, int); void fn_00a9dde4(int, int); void fn_00a9e92c(int, int); }
void f(int id, float v) { Sn* s = fn_00a9c84c(id, "SetFilterOutGain"); if (s) { int q = 0; int t = (int)(v * 4096.0f); if (t > -1) { q = t; if (t > 16384) q = 16384; } fn_00aa6e64(s->m_60, 25, q); } }
// as ._Z1fif 00a9d370
