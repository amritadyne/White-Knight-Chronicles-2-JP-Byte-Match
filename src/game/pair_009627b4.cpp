#include "wkc2.h"
#include "wkc2.h"
struct N { int z; N* nx; char n[32]; }; extern "C" { int fn_00bc8710(const char*); int fn_00bc97a0(const char*, const char*); }
extern "C" N* fn_009627b4(N** h, const char* k) { N* n = *h; if (!k) return 0; for (; n; n = n->nx) if (fn_00bc8710(n->n) > 0 && fn_00bc97a0(n->n, k) == 0) return n; return 0; }
