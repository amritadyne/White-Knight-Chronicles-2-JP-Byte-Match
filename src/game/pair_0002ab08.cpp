#include "wkc2.h"
struct E { u32 z[8]; vector float a; }; struct B { u32 z[12]; }; extern "C" extern const vector unsigned int g_0002ab08_0; inline void cp(vector float* d, const vector float* s) { *d = vec_sel(*s, *d, g_0002ab08_0); }
extern "C" {
extern "C" void fn_0002ab08(char* s, int i, vector float* v) { u32 o = i * 48; cp((vector float*)(o + 32 + *(u32*)(s + 24)), v); cp((vector float*)(o + 48 + *(u32*)(s + 24)), v + 1); }
}
