#include "wkc2.h"
extern "C" struct S { char p[10288]; union { struct { u8 z, k; }; struct { u64 a : 32, b : 1, c : 1, d : 30; }; }; }; extern "C" int fn_008f56a4(S* s) { return s->k || (int)s->b || s->c; }
