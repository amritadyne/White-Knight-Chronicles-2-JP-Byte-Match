#include "wkc2.h"
struct T5 { u32 a[5]; }; extern "C" { static const char pad_007fb304[56] = {1}; static const char* __attribute__((used)) stub_anchor_007fb304() { return pad_007fb304; } } static const T5 tt = {{1, 2, 3, 4, 5}}; struct S { char q[416]; void* p; u16 z; s16 i; }; extern "C" void fn_007f0a28(void*, u32, int);
extern "C" void fn_007fb304(S* s) { T5 t = tt; fn_007f0a28(s->p, t.a[s->i], 1); }
