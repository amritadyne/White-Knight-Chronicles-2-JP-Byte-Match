#include "wkc2.h"
static const char nm_00295680[8] = "nocap"; extern "C" { static const char* __attribute__((used)) stub_anchor_00295680() { return nm_00295680; } }
static const float ta[2] = {1, 2}; static const float tb[2] = {1, 2};
struct S { u64 z; u64 h : 36, k : 4, l : 24; };
extern "C" void fn_00295680(S* s, float* a, float* b) { if (a) *a = ta[(int)s->k > 0]; if (b) *b = tb[(int)s->k > 0]; }
