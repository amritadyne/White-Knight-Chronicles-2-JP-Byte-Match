extern "C" void stub_any();
#include "wkc2.h"
static inline void sw(u8* p) { u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void s2(u8* p) { u8 a = p[0]; p[0] = p[1]; p[1] = a; }
void f_00b13798(u8* t) { sw(t + 32); sw(t + 36); sw(t + 40); sw(t + 44); s2(t + 48); sw(t + 52); s2(t + 56); s2(t + 58); }
// as ._Z10f_00b13798Ph 00b13798
