#include "wkc2.h"
static char pad_0006dfa8[8]; extern "C" void* stub_pad_0006dfa8() { return pad_0006dfa8; } typedef vector float vf; struct V { vf v; V(vf a) : v(a) {} V(float a, float b, float c, float d) { v = (vf){a, b, c, d}; } };
extern "C" {
extern "C" void fn_0006dfa8(void* s, u8 i, vf* o) { static V t[6] = {V((vf){1,0,0,0}), V((vf){-1,0,0,0}), V((vf){0,1,0,0}), V((vf){0,-1,0,0}), V((vf){0,0,1,0}), V((vf){0,0,-1,0})}; *o = t[(u8)i].v; }
}
