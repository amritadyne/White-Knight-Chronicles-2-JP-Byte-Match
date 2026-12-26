extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
u64 f(const u8* p, int n) { u64 r = 0; for (int i = 0; i < n; i++) r = (r << 8) | *p++; return r; }
// as ._Z1fPKhi 00ae1940
