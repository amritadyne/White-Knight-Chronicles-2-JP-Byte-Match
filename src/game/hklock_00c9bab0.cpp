extern "C" void stub_any();
#include "wkc2.h"
template <class T_00c9bab0> struct Ar_00c9bab0 { T_00c9bab0* d; int n; int cap; T_00c9bab0& operator[](int i) { return d[i]; } };
static inline void sw(char& a, char& b) { char t = a; a = b; b = t; }
struct St_00c9bab0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual int rd(void*, int);  };
struct T_00c9bab0 { int a, b; St_00c9bab0* s; u8 sw; };
extern "C" void fn_00c9bab0(T_00c9bab0* t, void* d, int sz, int n) { t->s->rd(d, sz * n); if (t->sw) { char* p = (char*)d; switch (sz) { case 2: for (int i = 0; i < n; i++) { sw(p[0], p[1]); p += 2; } break; case 4: for (int i = 0; i < n; i++) { sw(p[0], p[3]); sw(p[1], p[2]); p += 4; } break; case 8: for (int i = 0; i < n; i++) { sw(p[0], p[7]); sw(p[1], p[6]); sw(p[2], p[5]); sw(p[3], p[4]); p += 8; } break; } } }
// as .fn_00c9bab0 00c9bab0
