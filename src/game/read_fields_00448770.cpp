#include "wkc2.h"
struct Value { int type, value; };
struct P { int a, b, c; };
struct Rec { char p[8]; P v[9]; };
struct M_ { char p[64]; int cur; Rec* recs; };
extern M_* M;
extern "C" { int fn_00041b4c(Value*); char* fn_00041bd0(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }
extern "C" {
// reads one value per record
int fn_00448770(Value* a, u32 n) {
if (!M->recs) return 0; int c = M->cur; P* p = M->recs[c].v; int i; for (i = 0; i < n; i++) { p->b = fn_00041b4c(a++); p++; } return 1;
}
}
