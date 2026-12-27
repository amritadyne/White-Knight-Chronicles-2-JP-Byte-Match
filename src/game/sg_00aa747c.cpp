#include "wkc2.h"
struct Rg_00aa747c { int a, b, n, c; }; struct Gt_00aa747c { char z[12]; Rg_00aa747c m_12[8]; struct { int a, b, n, c; } m_140[8][32]; }; Gt_00aa747c g_01539b38_ = {1};
int f_00aa747c(u32 ch, int a, int n) { int e = a + n - 1; if (ch <= 7 && a <= e) { g_01539b38_.m_12[ch].c = a; g_01539b38_.m_12[ch].n = e - a + 1; g_01539b38_.m_12[ch].b = e; g_01539b38_.m_12[ch].a = a; for (int i = 0; i < 32; i++) { g_01539b38_.m_140[ch][i].c = a; g_01539b38_.m_140[ch][i].n = e - a + 1; g_01539b38_.m_140[ch][i].b = e; g_01539b38_.m_140[ch][i].a = a; } return n; } return 0; }
// as ._Z10f_00aa747cjii 00aa747c
