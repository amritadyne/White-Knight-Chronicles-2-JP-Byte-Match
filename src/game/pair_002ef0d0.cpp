#include "wkc2.h"
#include "wkc2.h"
struct P { float a, b, c, d; s64 k; }; extern "C" void fn_00018d68(P*);
extern "C" void fn_002ef0d0(void*, P* p, float a, float b, float c, s64 k) { fn_00018d68(p); p->b = 1.0f; if (a >= 0) p->d = a; if (b >= 0) p->a = b; if (c >= 0) p->c = c; if (k >= 0) p->k = k; }
