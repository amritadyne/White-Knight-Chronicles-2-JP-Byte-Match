#include "wkc2.h"
#include "wkc2.h"
struct H5 { char z[108]; }; extern "C" { void fn_00089b04(H5*); int fn_00089e50(H5*, const void*, void*); void fn_00089fa8(H5*, u8*); }
extern "C" void fn_00088c38(u8* d, const u8* k, int n) { H5 h; fn_00089b04(&h); u8 m[20]; fn_00089e50(&h, k, (void*)n); fn_00089fa8(&h, m); for (int i = 0; i < 56; i++) d[i] = k[i % n] ^ m[(i / n + i) % 20] ^ i;}
