#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct Q { u64 b : 1, c : 63; }; struct S { int z; Q* q; }; extern "C" int fn_0041d3fc(S* s) { return s->q ? !id(s->q->b) : 0; }
