#include "wkc2.h"
static char pad_0006f050[40000];
extern "C" { static char* __attribute__((used)) stub_anchor_0006f050() { return pad_0006f050; } }
static u8 tb[16];
extern "C" int fn_0006f050(int i) { return (u32)i <= 15 ? tb[i] : 0; }
