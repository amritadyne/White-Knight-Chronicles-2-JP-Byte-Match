#include "wkc2.h"
struct Value { int t, v; }; struct Record { char p[8]; s16 z; char q[10]; u32 a : 10; u32 hi : 3; u32 lo : 19; int w; }; struct Manager { char p[2900]; Record* recs; char q[2]; u16 cur; }; extern Manager* g_004295ac_0; extern "C" { int fn_00041b4c(Value*); float fn_00041b94(Value*);
extern "C" bool fn_004295ac(Value* args, int argc) { int v = fn_00041b4c(args++); Record* r = &g_004295ac_0->recs[g_004295ac_0->cur]; r->hi = v; if (argc > 1) r->z = (int)(fn_00041b94(args) * 1000.0f); return 1; } }
