#include "wkc2.h"
struct K { u64 a, b; K() {} K(const K& o) { a = o.a; b = o.b; } }; extern "C" K fn_000768d0(void*, int);
extern "C" K fn_0006942c(void* p, int n) { K k; k.a = 0; k.b = 0; if (p && n) k = fn_000768d0(p, n); return k; }
