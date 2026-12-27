#include "wkc2.h"
struct Sn { char z0[4]; Sn* m_4; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[71]; u8 m_289; char z290[2]; char m_292; u8 m_293; char z294[2]; u32 m_296; const char* m_300; char z304[76]; char m_380, m_381, m_382, m_383; char m_384; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; char z408[132]; int m_540; long long m_544; long long z552; float m_560; };
extern "C" { double fn_00a95be4(int, int, long long, int, int); float fn_00a78b30(float); Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); int fn_00a9c3ac(int); }
#include <math.h>
static inline float sq(float x) { float r; __asm__("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }
float f(int id) { Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (!s) return 0.0f; switch ((signed char)s->m_16) { case 0: return fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17); case 3: return (float)((double)s->m_544 / (double)(int)s->m_24); } return 0.0f; }
// as ._Z1fi 00a9f65c
