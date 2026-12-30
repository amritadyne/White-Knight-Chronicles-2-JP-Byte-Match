// Moves what is still needed to the end of the buffer's first blocks, keeping reads aligned to 512 bytes.
#include "wkc2.h"
extern "C" { void* fn_00c86b58(void* d, const void* s, int n); }
struct Rd { int v; int m4; int m8; char* buf; int end; int m20; int m24; int mark; int limit; void f() __asm__("xg"); };
void Rd::f() { if (mark < 0) { end = 0; m20 = 0; return; } const int av = end - mark; if (limit < av) { end = 0; m20 = 0; mark = -1; limit = -1; return; } const int k = av / 512; if (mark == 0) return; const int rem = av - k * 512; const int gap = rem ? 512 - rem : 0; fn_00c86b58(buf + gap, buf + mark, av); mark = gap; m20 = end = (k + (rem ? 1 : 0)) * 512; }
// as .xg 00ca38bc
