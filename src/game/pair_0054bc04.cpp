#include "wkc2.h"
static char pad_0054bc04[2428];
extern "C" { static char* __attribute__((used)) stub_anchor_0054bc04() { return pad_0054bc04; } }
static u32 tb[16]; static u32 tc[16];
extern "C" u32 fn_0054bc04(int i) { return tc[i] != tb[i] ? tb[i] : 0; }
