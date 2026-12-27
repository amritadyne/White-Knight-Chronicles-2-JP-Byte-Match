#include "wkc2.h"
extern "C" struct N { int k; int z; N* n; }; extern "C" u32 fn_0031118c(N* n) { u32 c = 0; if (!n) return c; int k = n->k; while (n && n->k == k) { n = n->n; c++; } return c; }
