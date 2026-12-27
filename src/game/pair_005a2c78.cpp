#include "wkc2.h"
static char pad_005a2c78[72];
extern "C" { static char* __attribute__((used)) stub_anchor_005a2c78() { return pad_005a2c78; } }
static u8 ta[16]; static u8 tb[16];
extern "C" { static int __attribute__((used)) stub_a2_005a2c78(int i) { return ta[i]; } }
extern "C" int fn_005a2c78(int i, int k) { if (k) return ta[i]; return tb[i]; }
