#include "wkc2.h"
struct Value { int t, v; }; struct P { u16 a; s16 b; }; struct Record { P v[65]; }; struct Manager { char p[2368]; Record* recs; char q[2]; u16 cur; }; extern Manager* g_004296c8_0; extern "C" { int fn_00041b4c(Value*); float fn_00041b94(Value*);
extern "C" bool fn_004296c8(Value* args, int argc) { Record* r = &g_004296c8_0->recs[g_004296c8_0->cur]; for (int i = 0; i < argc; i++) { r->v[i].b = (int)(fn_00041b94(args++) * 100.0f); } return 1; } }
