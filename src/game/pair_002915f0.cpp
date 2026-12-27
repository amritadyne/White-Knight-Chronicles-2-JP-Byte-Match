#include "wkc2.h"
extern "C" struct X { char p[271648]; u64 a : 1, b : 1, c : 30, d : 32; }; struct G { char p[160]; X* x; }; extern G* g_002915f0_0; extern "C" void fn_002915f0() { X* x = g_002915f0_0->x; x->d = 0; x->b = 0; }
