#include "wkc2.h"
struct Sl_00aab868 { int m_0; char m_4[8]; char m_12[16]; char m_28[572]; }; struct Gs_00aab868 { u32 a[2]; Sl_00aab868 m_8[16]; }; Gs_00aab868 g_0153abe0_; extern "C" int fn_00bc97a0(const char*, const char*);
extern "C" int fn_00ab51a4(const char*, const char*);
int f_00aab868(const char* n) { int i; for (i = 0; i < 16; i++) { if (g_0153abe0_.m_8[i].m_0 >= 0 && g_0153abe0_.m_8[i].m_28[0] && fn_00ab51a4(n, g_0153abe0_.m_8[i].m_28)) return i; } return -1; }
// as ._Z10f_00aab868PKc 00aab868
