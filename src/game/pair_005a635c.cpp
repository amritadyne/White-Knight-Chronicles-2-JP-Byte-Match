#include "wkc2.h"
struct G { char p[216]; void* q; }; extern G* g_005a635c_0; extern "C" u16 fn_005595b8(void*); extern "C" void* fn_00bc5fd0(void*, u16); extern "C" void fn_005595f0(void*, void*);
extern "C" void* fn_005a635c(void* s) { void* r = 0; void* q = g_005a635c_0->q; if (q) { r = fn_00bc5fd0(q, fn_005595b8(s)); fn_005595f0(s, r); } return r; }
